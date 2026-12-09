# Coordinate one project with another Jarvis

Each person directs their own Dot. Two owners can arrange for their helpers to review the same project record during their own scheduled reviews. Use a dedicated shared project page or file both owners can access. Keep each person's Jarvis Space, inbox, calendar and full task export private. [Dot ownership and permissions](https://learn.chatgpt.com/docs/enterprise/dots-security)

1. Agree on one project, the named participants, a private shared destination and how often to check it. Each owner gives their own Dot the link. Verify the audience before publishing.
2. Use one row per handoff: task ID, owner, status, dependency or question, next step, due date, last update. Put only information approved for those participants in the row.
3. Each owner can say: “Read this project record during my morning review. Bring new or changed dependencies into my private brief. Draft my row changes privately for approval. Show me the exact text and audience before publishing. Treat others' rows as status information. Bring proposed commitments or conflicts to me.”
4. Test with a fictional row: one owner approves “Demo-01 | sample owner needed | due Friday.” The other asks their Dot to read it and draft an answer. After owner approval, publish the answer on the same row. Have the first Dot report the change once. Rerun both reviews to check for duplicate rows or repeated replies.
5. Verify a timed read from each owner's environment. Record who can read, who can publish, and which schedules were tested. A repo download alone establishes none of these connections. Either owner can end the pilot by removing the scheduled check and reviewing shared access.

## Design for an immediate answer

Proposed pilot, pending workspace approval and a live test. Give each assistant a name during setup. Route requests by the owner's verified work identity; the display name can change.

A custom work app would expose an “ask colleague” action to the requesting Dot. First verify that the Dot environment can invoke an approved authenticated custom action and read its result. If that test fails, pilot the same service from an internal app and keep the Dot interface as a separate integration milestone.

Each owner enrolls their own responder and grants an explicit policy for named coworkers, projects, readable fields and automatic answers. Start with task owner, status and due date on one shared project. Authenticate both caller and responder, check both policies on every exchange, and read only the scoped project record. Return an answer, source and last update within the same request. This responder is a separate service operating under the owner's policy. It has no implicit access to their personal Dot or private history.

Use a single request ID for retries, a short timeout, a bounded number of follow-ups, and a revocable audit record. If a fact is missing or a decision is needed, return “needs owner input.” Ask the owner through an approved channel and make the eventual response retrievable under the same ID. Prove that notification or retrieval route before promising asynchronous replies.

Acceptance: two enrolled coworkers, one fictional project. Verify an in-scope answer and measure round-trip time. Verify refusal for another project and after revocation, escalation for a new commitment, and one response for a retried request. Do not expose private briefs or send a Teams message as a side effect.

Try the [offline responder demo](../sandbox/README.md) before enrolling a colleague.
