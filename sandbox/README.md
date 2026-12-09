# Ask a simulated colleague

This offline demo runs two Python processes. The caller starts a fictional Will responder, sends a question on standard input, and checks the reply ID. It needs Python 3.9+ and the repository on the connected computer. It uses no accounts or network and makes no changes to tasks. No service remains running.

## Try it in your own Dot

Send this in your Dot conversation:

> Use my connected computer to open the Jarvis repo. From the repo folder run `python3 sandbox/ask.py "Who owns the evaluation sample and when is it due?"` (on Windows use `py -3` in place of `python3`). Report the returned facts, source, request ID, and measured round trip. If you can't execute the command, say so. Use the fictional sandbox only.

The ID is generated for each call. Check Dot's local task activity for the command and compare the ID with its reply. Reading the example answer from GitHub does not exercise the responder. A successful run confirms Dot can use the local tool through its connected computer. The printed duration covers only the subprocess exchange.

## Pilot limits

Supported questions are “Who owns the evaluation sample?”, “Who owns the evaluation sample and when is it due?”, and “What is the sample status?”. Other questions return needs_owner_input without contacting anyone. The recipient and task arguments select a fixture; they do not authenticate users. This is a local rehearsal for the [two-owner pilot](../docs/team-sync.md). Production enrollment, authorization and remote transport are separate work.
