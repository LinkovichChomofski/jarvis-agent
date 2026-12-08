"""Build a read-only weekly work plan from a JSON snapshot."""

import argparse
import json
from datetime import date, datetime, timedelta
from pathlib import Path


def read_time(value):
    timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if timestamp.utcoffset() is None:
        raise ValueError("Calendar times must include a UTC offset.")
    if timestamp.second or timestamp.microsecond:
        raise ValueError("Calendar times must be aligned to a whole minute.")
    return timestamp


def interval(item):
    start = read_time(item["start"])
    end = read_time(item["end"])
    if end <= start:
        raise ValueError("An interval must end after it starts.")
    return start, end


def subtract(slots, busy_start, busy_end):
    available = []
    for start, end in slots:
        if end <= busy_start or start >= busy_end:
            available.append((start, end))
            continue
        if start < busy_start:
            available.append((start, busy_start.astimezone(start.tzinfo)))
        if busy_end < end:
            available.append((busy_end.astimezone(start.tzinfo), end))
    return available


def plan_week(snapshot):
    slots = sorted(interval(window) for window in snapshot["work_windows"])
    if any(end > next_start for (_, end), (next_start, _) in zip(slots, slots[1:])):
        raise ValueError("Work windows must not overlap.")
    for event in snapshot["busy"]:
        slots = subtract(slots, *interval(event))

    tasks = snapshot["tasks"]
    ids = [task["id"] for task in tasks]
    if len(set(ids)) != len(ids):
        raise ValueError("Task IDs must be unique.")

    def due_date(task):
        return date.fromisoformat(task["due"]) if task.get("due") else date.max

    open_tasks = sorted(
        (task for task in tasks if not task.get("completed", False)),
        key=lambda task: (not task["client_commitment"], due_date(task), task["id"]),
    )
    week_start = date.fromisoformat(snapshot["week_start"])
    blocks, decisions = [], []
    for task in open_tasks:
        minutes = task.get("minutes")
        if type(minutes) is not int or minutes < 1:
            decisions.append({"task": task, "reason": "Needs a duration estimate"})
            continue
        duration = timedelta(minutes=minutes)
        due = due_date(task)
        # Overdue work stays visible and can still take the earliest available slot.
        limit = date.max if due < week_start else due
        for index, (start, end) in enumerate(slots):
            finish = start + duration
            if finish <= end and finish.date() <= limit:
                blocks.append({
                    "task": task,
                    "start": start.isoformat(timespec="minutes"),
                    "end": finish.isoformat(timespec="minutes"),
                    "overdue": due < week_start,
                })
                slots[index:index + 1] = [(finish, end)] if finish < end else []
                break
        else:
            decisions.append({"task": task, "reason": "No available block before the deadline" if limit != date.max else "No available block"})
    return {"week_start": snapshot["week_start"], "blocks": blocks, "decisions": decisions}


def render_markdown(plan):
    lines = [f'# Weekly preview for {plan["week_start"]}', "", "## Proposed work blocks", ""]
    for block in plan["blocks"]:
        title = block["task"]["title"]
        overdue = " (overdue)" if block["overdue"] else ""
        lines.append(f'- {block["start"]} to {block["end"]} · {title}{overdue}')
    if not plan["blocks"]:
        lines.append("No work blocks proposed.")
    lines.extend(["", "## Decisions", ""])
    for decision in plan["decisions"]:
        lines.append(f'- {decision["task"]["title"]} · {decision["reason"]}')
    if not plan["decisions"]:
        lines.append("No capacity or estimate decisions.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--json", action="store_true", help="Print the plan as JSON.")
    args = parser.parse_args()
    try:
        result = plan_week(json.loads(args.snapshot.read_text(encoding="utf-8")))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2) if args.json else render_markdown(result))


if __name__ == "__main__":
    main()
