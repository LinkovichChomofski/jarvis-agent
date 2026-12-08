# Your First 15 Minutes With Jarvis

You can do this without connecting an account. Use the [fictional week](../examples/sample-week.json), and keep your first run in preview.

## Minutes 0–5 · Ask for a plan

Upload the sample file in a private ChatGPT chat, or open this repo in Codex. Paste:

> Use the attached sample week to make a Monday brief. Use only the sample. Put client work first. Propose personal work blocks around the busy calendar time, and show me what will not fit before its deadline. Make no changes to any app. Lead with the next action.

You should see two proposed blocks on Monday and one on Tuesday. Monday's busy time stays free of work blocks. The overdue customer notes remain visible, the internal training notes are flagged because the work will not fit, and the process improvements task needs a time estimate.

If you want to check a deterministic version, run `python3 plan_week.py examples/sample-week.json` from the project folder.

## Minutes 5–10 · Steer it

Paste:

> The customer kickoff is now the first priority. Keep the original deadline for the training notes and show me options if it still will not fit. What changed in the plan?

Check whether it adjusted the next action, protected the busy time, and kept the existing commitment. Try one more correction in your own words.

## Minutes 10–15 · Try your own work in preview

After following the [setup guide](setup.md), ask:

> Make a private preview of next week using my selected task lists and work calendar. Include the most important client action, unfinished work, proposed work blocks, meeting preparation, and decisions for me. Label any missing data and draft any suggested replies in this chat. Do not send, book, or change anything yet.

Compare a task and a calendar event against the originals. Tell Jarvis what was helpful and correct one decision. When the preview is reliable, test one authorized action from the setup guide.
