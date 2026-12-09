# Run the Monday Preview on Your Mac

This route reads Exchange tasks through Apple Reminders. The preview and run status stay on your Mac. It works with macOS 14 or newer, the Swift command-line tools, and Python 3.9 or newer.

## Try it with fictional data

From the Jarvis repository, run:

```sh
preview_dir="$(mktemp -d)"
python3 jarvis_local.py run --state-dir "$preview_dir" \
  --fixture examples/reminders-snapshot.json --week-start 2027-01-11
open "$preview_dir/monday-brief.md"
```

## Verify your live lists

Open Apple Reminders and identify the exact list names under **Exchange**. Build the reader and approve the macOS Reminders prompt once. Apple exposes a full-access permission for Reminders. The helper uses that permission to read the selected Exchange lists and implements zero write operations. [Apple EventKit access](https://developer.apple.com/documentation/eventkit/accessing-the-event-store)

```sh
integrations/reminders/build.sh
open -W -n -a "$HOME/Library/Application Support/Jarvis/JarvisReminders.app" --args authorize
python3 jarvis_local.py run --list 'Tasks' --list 'Your project list'
```

Replace the example list names with your own. The runner creates `monday-brief.md` and `status.json` under `~/Library/Application Support/Jarvis`. Check `python3 jarvis_local.py status` for the last run. If a run is blocked, its status records the error and the last successful preview stays available.

## Schedule the daily handoff

Use this option only with an approved private work OneDrive folder. In OneDrive on the web, inspect **Manage access** on the folder. Sync a harmless test file from your Mac, then ask Dot to read it from the web link before exporting real tasks. Use a new destination file. The snapshot contains open task titles, due dates and priorities, plus a source label, schema version and capture time.

Run the following from the downloaded repository in Terminal. Replace the sample destination and list names. The destination folder must already exist. This example uses 6:45 every morning in the Mac’s local time zone. Keep the Mac available and signed in with OneDrive syncing.

```sh
state="$HOME/Library/Application Support/Jarvis"
dest="$HOME/Library/CloudStorage/OneDrive-YOURWORKACCOUNT/Jarvis/jarvis-daily-tasks.json"
cp jarvis_local.py "$state/jarvis_local.py"
python3 "$state/jarvis_local.py" run --list 'Tasks' --list 'Your project list' --export-path "$dest"
```

Check for success and verify the file via OneDrive on the web. Install the following job once, after a successful export. If you already have a Jarvis job, inspect the existing schedule before replacing it.

```sh
mkdir -p "$HOME/Library/LaunchAgents"
agent="$HOME/Library/LaunchAgents/org.jarvisstarter.weekly.plist"
python3 "$state/jarvis_local.py" launch-agent --daily --hour 6 --minute 45 --list 'Tasks' --list 'Your project list' --export-path "$dest" > "$agent"
plutil -lint "$agent" && launchctl bootstrap "gui/$(id -u)" "$agent"
launchctl kickstart -p "gui/$(id -u)/org.jarvisstarter.weekly"
```

The service name is historical. The generated schedule runs daily. Give Dot the private OneDrive file link and use the prompts in [Set up your own Jarvis](start-here.md). Verify the next timed run using the new timestamp in both OneDrive and Daily Priorities. To disable the Mac job, run `launchctl bootout "gui/$(id -u)/org.jarvisstarter.weekly"` and move the plist out of LaunchAgents. Manage the cloud reviews separately in Scheduled.
