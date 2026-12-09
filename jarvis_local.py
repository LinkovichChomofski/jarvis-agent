"""Prepare a private, read-only weekly brief from Exchange lists on a Mac."""

import argparse
import fcntl
import json
import os
import plistlib
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


STATE_DIR = Path.home() / "Library" / "Application Support" / "Jarvis"
PACIFIC = ZoneInfo("America/Los_Angeles")
LABEL = "org.jarvisstarter.weekly"


def read_snapshot(state_dir, lists):
    bundle = state_dir / "JarvisReminders.app"
    # Use the same application launch path for permission and for scheduled reads.
    with tempfile.TemporaryDirectory(dir=state_dir) as folder:
        output = Path(folder) / "snapshot"
        errors = Path(folder) / "errors"
        output.touch(mode=0o600)
        errors.touch(mode=0o600)
        result = subprocess.run(
            ["/usr/bin/open", "-W", "-n", "-g", "-a", str(bundle),
             "--stdout", str(output), "--stderr", str(errors), "--args", "snapshot", *lists],
            capture_output=True, text=True, timeout=90,
        )
        if result.returncode or not output.stat().st_size:
            raise RuntimeError(errors.read_text().strip() or result.stderr.strip()
                               or "The Reminders app closed without returning a snapshot.")
        return json.loads(output.read_text(encoding="utf-8"))


def task_line(task):
    # Keep synced titles as inert text in Markdown.
    title = " ".join(task["title"].split())
    for character in ("\\", "`", "*", "_", "[", "]", "<", ">", "!", "#", "|"):
        title = title.replace(character, "\\" + character)
    return f'- {title}' + (f' · due {task["due"]}' if task.get("due") else "")


def render_brief(snapshot, week_start):
    through = week_start + timedelta(days=6)
    due_dates = {task["id"]: date.fromisoformat(task["due"]) if task.get("due") else None
                 for task in snapshot["tasks"]}
    if len(due_dates) != len(snapshot["tasks"]):
        raise ValueError("The source returned duplicate task IDs.")
    ranked = sorted(snapshot["tasks"], key=lambda task: (
        due_dates[task["id"]] or date.max,
        task.get("priority", 0) or 10,
        task["title"].casefold(),
    ))
    lines = [
        f"# Monday Brief · Week of {week_start}", "",
        f'Read-only preview from Apple Reminders. Snapshot captured {snapshot["capturedAt"]}.',
    ]
    groups = [
        ("Carryover", lambda due: due is not None and due < week_start),
        ("Due this week", lambda due: due is not None and week_start <= due <= through),
        ("Undated", lambda due: due is None),
    ]
    for label, matches in groups:
        items = [task_line(task) for task in ranked if matches(due_dates[task["id"]])]
        lines.extend(["", f"## {label}", "", *(items or ["No open items in this group."])])
    later = sum(due is not None and due > through for due in due_dates.values())
    lines.extend([
        "", f"Open items after this week: {later}.", "",
        "Calendar availability, client priority, meeting prep, and reply drafts are reviewed in ChatGPT.",
    ])
    return "\n".join(lines) + "\n"


def atomic_write(path, content):
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(content)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def run(state_dir, week_start, lists, fixture, export_path=None, source_label="Exchange Reminders"):
    state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    status_path = state_dir / "status.json"
    brief_path = state_dir / "monday-brief.md"
    with (state_dir / ".run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        status = {
            "week_start": week_start.isoformat(),
            "started_at": datetime.now(PACIFIC).isoformat(),
            "mode": "fixture" if fixture else "exchange",
        }
        try:
            source = json.loads(fixture.read_text(encoding="utf-8")) if fixture else read_snapshot(state_dir, lists)
            brief = render_brief(source, week_start)
            atomic_write(brief_path, brief.encode("utf-8"))
            if export_path:
                payload = {
                    "schema_version": 1,
                    "source": source_label,
                    "exported_at": source["capturedAt"],
                    "tasks": [{"title": task["title"], "due_date": task.get("due"),
                               "priority": task["priority"]} for task in source["tasks"]],
                }
                atomic_write(export_path, (json.dumps(payload, ensure_ascii=False) + "\n").encode())
            status.update(result="success", task_count=len(source["tasks"]))
        except (OSError, subprocess.SubprocessError, RuntimeError, TypeError, ValueError, KeyError) as error:
            status.update(result="failed", error=str(error))
        status["finished_at"] = datetime.now(PACIFIC).isoformat()
        atomic_write(status_path, (json.dumps(status, indent=2) + "\n").encode("utf-8"))
    return status


def launch_agent(state_dir, lists, hour, minute, daily=False, export_path=None, source_label="Exchange Reminders"):
    arguments = [str(Path(sys.executable).resolve()), str(Path(__file__).resolve()),
                 "run", "--state-dir", str(state_dir)]
    for name in lists:
        arguments.extend(["--list", name])
    if export_path:
        arguments.extend(["--export-path", str(export_path), "--source-label", source_label])
    interval = {"Hour": hour, "Minute": minute}
    if not daily:
        interval["Weekday"] = 1
    return {
        "Label": LABEL,
        "ProgramArguments": arguments,
        "StartCalendarInterval": interval,
        "StandardOutPath": str(state_dir / "runner.log"),
        "StandardErrorPath": str(state_dir / "runner-error.log"),
        "Umask": 0o077,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("run", "status", "launch-agent"))
    parser.add_argument("--state-dir", type=Path)
    parser.add_argument("--list", action="append", default=[], help="Exact Exchange list name. Repeat for each list.")
    parser.add_argument("--daily", action="store_true", help="Schedule every day, including weekends.")
    parser.add_argument("--source-label", default="Exchange Reminders")
    parser.add_argument("--export-path", type=Path)
    parser.add_argument("--fixture", type=Path, help="Test snapshot. Requires a separate explicit state directory.")
    parser.add_argument("--week-start", type=date.fromisoformat)
    parser.add_argument("--hour", type=int, choices=range(24), default=7, metavar="0–23")
    parser.add_argument("--minute", type=int, choices=range(60), default=30, metavar="0–59")
    args = parser.parse_args()
    os.umask(0o077)
    state_dir = (args.state_dir or STATE_DIR).expanduser().resolve()

    if args.fixture and (args.command != "run" or not args.state_dir or state_dir == STATE_DIR.resolve()):
        parser.error("Test fixtures require run and a separate --state-dir.")
    if args.command == "status":
        status = state_dir / "status.json"
        print(status.read_text(encoding="utf-8").strip() if status.exists() else "No run recorded.")
        return
    if not args.fixture and (not args.list or len(args.list) != len(set(args.list))):
        parser.error("Specify each Exchange list once with --list.")
    if args.command == "launch-agent":
        sys.stdout.buffer.write(plistlib.dumps(launch_agent(state_dir, args.list, args.hour, args.minute, args.daily, args.export_path, args.source_label)))
        return
    today = datetime.now(PACIFIC).date()
    week_start = args.week_start or (today - timedelta(days=today.weekday()))
    if week_start.weekday() != 0:
        parser.error("--week-start must be a Monday.")
    status = run(state_dir, week_start, args.list, args.fixture, args.export_path, args.source_label)
    print(json.dumps(status, indent=2))
    if status["result"] != "success":
        sys.exit(1)


if __name__ == "__main__":
    main()
