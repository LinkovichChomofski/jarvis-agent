# Set Up Your Agent

Jarvis is a workflow you teach ChatGPT or Codex. It brings together your tasks and calendar, proposes what to do next, and asks you about conflicts. Start with a test, then give it specific permissions as you learn what it does well.

## 1. Make a private home

In ChatGPT, switch to the workspace your organization uses for work. Create a private Space named **Jarvis**, with a Page named **Monday Brief**. If Spaces is unavailable, use a private standing chat. [Create a ChatGPT Space](https://learn.chatgpt.com/docs/space/getting-started)

In ChatGPT Work, open a chat and paste the first prompt from the [walkthrough](walkthrough.md). In Codex, open this repository as a project and ask `$jarvis-weekly` for a preview. The skill is bundled in this repo, and available project tools still depend on your workspace. [How Codex loads skills](https://learn.chatgpt.com/docs/build-skills)

## 2. Connect the tools you already use

1. Open **Plugins** and connect Outlook Calendar and Outlook Email with your work account if available. Start by asking for the title and time of one event you can verify yourself.
2. Open your Outlook tasks and identify the list you want Jarvis to use. **Planned** in Outlook is a Microsoft To Do view. A **Planner** board is a separate source. For Planner, have the agent verify it can read one task in the actual board. [Outlook To Do views](https://support.microsoft.com/en-us/outlook/create-and-manage-task-lists-with-my-day-in-outlook)
3. For Microsoft To Do, use an existing approved integration if your organization provides one. On a Mac where Apple Reminders already displays your work Exchange lists, an agent with local app access can use that view for a manual rehearsal. Check the account label if two lists have the same name. [Exchange in Apple Reminders](https://support.apple.com/en-ca/guide/reminders/remnd5faf3ad/mac)
4. For unattended To Do access, ask your workspace administrator about an approved Microsoft Graph integration. Verify the lists using delegated `Tasks.Read` before requesting `Tasks.ReadWrite` for a deployed integration. Graph Explorer approval applies to Graph Explorer. To connect your own server, your workspace needs an authenticated, reachable MCP endpoint. [Microsoft Graph To Do](https://learn.microsoft.com/en-us/graph/api/todo-list-lists?view=graph-rest-1.0) · [Custom MCP connections](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

## 3. Give Jarvis your rules

Paste this into your private Jarvis chat and adjust the bracketed choices.

> My working hours are [hours and time zone]. My task lists are [names]. For my weekly brief, give client commitments first priority, carry forward unfinished work, and preserve existing deadlines. Show me anything that will not fit. Use read-only preview for the first run. Ask before changing meetings with other attendees. Every message is a draft for my review.

After reviewing the preview, try one disposable change at a time. Ask Jarvis to create a personal calendar block with no attendees, save a draft with no recipients, and test an edit on a task created for the exercise if its source permits writes. Confirm each in the app and clean up the test items.

## 4. Schedule and verify

Choose the brief deadline and time zone. Leave enough lead time for the run to gather data. Open **Scheduled**, create the weekly task, and point it to your private brief destination. Confirm a run in that environment can reach each required source and save the brief. A local task that needs your Mac depends on the Mac being available. [Scheduled tasks](https://learn.chatgpt.com/docs/automations)

For Teams, start with read-only chat access and draft replies in ChatGPT. Immediate message-based processing needs a separately deployed and authorized event integration. Test notifications and reply drafting separately from the Monday Brief. [Microsoft Teams event notifications](https://learn.microsoft.com/en-us/graph/teams-changenotifications-chatmessage)
