# Jarvis Agent Starter

A personal work assistant that turns a task backlog and calendar into a weekly brief. Start with a preview, then decide which actions your agent can take. The first run can use sample data and needs no Microsoft permissions.

Give your work Dot the [start file](https://github.com/LinkovichChomofski/jarvis-agent/blob/main/START-HERE.txt) and ask it to walk you through setup on your computer. After your personal review works, two colleagues can try the [shared project handoff](docs/team-sync.md).

[Windows directions](docs/windows.md) · [Mac Exchange export](docs/local-reminders.md) · [Daily and Monday review setup](docs/start-here.md)


- [Set up your agent](docs/setup.md) walks through ChatGPT, your work apps, and the first private brief.
- [15-minute walkthrough](docs/walkthrough.md) is a hands-on exercise for people new to AI.
- [Jarvis weekly skill](.agents/skills/jarvis-weekly/SKILL.md) contains the reusable workflow for Codex.
- [Local Apple Reminders runner](docs/local-reminders.md) can create a private weekly preview on a Mac.
- [Sample week](examples/sample-week.json) is fictional and works with the optional offline planner.

## What you can try today

From ChatGPT Work or Codex, use the walkthrough to see a proposed week and practice correcting priorities. In Codex, open this repository as a project and invoke `$jarvis-weekly`. If you prefer a terminal, run the sample with Python 3.9 or newer. It reads a file and prints proposed work blocks and decisions.

```sh
python3 plan_week.py examples/sample-week.json
python3 -m unittest discover -s tests -v
```

## Work accounts and recurring runs

Start by checking which apps your workspace has enabled. A private brief can use sources your agent can access. Outlook calendar and draft actions require an approved Outlook connection. Microsoft To Do cloud access requires a separately authorized integration. The sample planner does not connect to Microsoft or ChatGPT. Real work data, credentials, and generated private briefs belong outside this public repository.

The starter includes workflow instructions and a rehearsal. A hosted Microsoft To Do connector, Teams event ingestion, and a live recurring agent require workspace-specific setup. See the [setup guide](docs/setup.md) for the acceptance checks.
