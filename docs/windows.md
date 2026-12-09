# Windows setup with Dot

In File Explorer, extract the starter ZIP. Open your work Dot and give it [START-HERE.txt](../START-HERE.txt). The practice task in that file needs no installs, PowerShell, or work data. If you want Dot to use the extracted folder, open its profile on this computer and review **Computers → Allow** if available. You can also paste the instructions one file at a time. [Connect computers and apps to Dot](https://learn.chatgpt.com/docs/dots/computers-and-apps)

## Read one real task

Open your work task list in Outlook To Do or your board in Planner. Pick a known open task. Tell Dot the exact source and list or board name. Ask it to retrieve the task and its due date with an approved work connection. If it can do so in the scheduled environment, use that source directly and continue to the [review setup](start-here.md). If only your private To Do lists are missing, use the cloud flow below if your organization permits it.

## Export Microsoft To Do with Power Automate

Dot can guide you through these steps in a browser. Use your work Microsoft account. This route runs in Microsoft's cloud once configured. Availability depends on the connectors and policies in your organization.

1. In your work OneDrive, create a private **Jarvis** folder. Check **Manage access**. Put a harmless text file in it and have Dot read it from the file link. For the export target, create a plain text file named exactly `jarvis-daily-tasks.json` containing `{}`. It becomes usable once the first successful run replaces its contents.
2. In Power Automate, choose **Create → Scheduled cloud flow**. Set **Recurrence** to every day, select your time zone, and choose a time before the review (for example 6:45 a.m. for a 7:15 review). Initialize an **Array** variable named **OpenTasks** with an empty array.
3. Add **Microsoft To-Do (Business) → List to-do's by folder (V2)** for each selected work list. Set **Top Count** to 999; the default is ten. If any list returns 999 entries, fail that run before updating the file and resolve full coverage with IT. Treat a failed list read the same way. [Microsoft connector reference](https://learn.microsoft.com/en-us/connectors/todo/)
4. For each list, loop over its returned tasks in sequence. Skip completed tasks. Use **Append to array variable** for each open task, mapping only its title, due date (YYYY-MM-DD or null), and priority (high = 1, normal = 5, low = 9). Keep loop concurrency off. Include undated tasks.
5. After all reads succeed, use **Compose** to build the object below. In the designer insert the expression **utcNow()** for the timestamp and the **OpenTasks** array variable for tasks, preserving the array type. This example shows the output shape.

   ```json
   {"schema_version":1,"source":"Work Microsoft To Do","exported_at":"2027-01-11T14:45:00Z","tasks":[{"title":"Example kickoff","due_date":null,"priority":5}]}
   ```
6. Add **OneDrive for Business → Update file**. Select the private JSON file and use the serialized Compose output as its contents. Keep the default success-only behavior so a failed read preserves the last successful export. Run a manual test. In OneDrive on the web, compare its timestamp, open count, and one known task with To Do. Give Dot the file link and have it quote the timestamp and count independently.
7. Follow the [daily and Monday setup](start-here.md). After the next timed run, verify both the flow's run history and the timestamp used in Daily Priorities. If your tenant blocks a connector, give IT the action name and error. Continue the sample walkthrough while access is pending.

To pause the export, turn off the flow under **My flows**. Pause the two Dot schedules separately if desired.
