# Jarvis Agent Starter

A personal work assistant that turns a task backlog and calendar into a weekly brief. Start with a preview, then decide which actions your agent can take. The first run can use sample data and needs no Microsoft permissions.

- [Set up your agent](docs/setup.md) walks through ChatGPT, your work apps, and the first private brief.
- [15-minute walkthrough](docs/walkthrough.md) is a hands-on exercise for people new to AI.
- [Jarvis weekly skill](.agents/skills/jarvis-weekly/SKILL.md) contains the reusable workflow for Codex.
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
