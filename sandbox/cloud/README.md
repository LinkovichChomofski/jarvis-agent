# Cloud pilot for the fictional task

Build from the repository root: `docker build -f sandbox/cloud/Dockerfile -t jarvis-pilot .`. Deploy the container behind HTTPS on an approved host. Configure JARVIS_PILOT_TOKEN in the host secret store with a randomly generated secret of at least 32 characters. Configure the calling integration through its credential store. Use this single-caller credential only for this fictional pilot.

POST /ask using Authorization: Bearer <pilot secret> and a JSON body containing id (a fresh request ID), recipient (will-demo), task (DEMO-01), and question (Who owns the evaluation sample and when is it due?). The responder echoes the ID and returns the fictional task fields.

The HTTP service is one half of the test. Register a supported authenticated cloud action or remote MCP adapter that can invoke it from the owner's Dot. A generic HTTP endpoint alone does not register a Dot tool. Verify this in the actual work workspace before provisioning a production service. With both laptops offline, ask from mobile, compare the fresh ID with the cloud run, test a denied caller and an out-of-scope task. Use platform logs that omit tokens and question bodies.

For real colleagues replace the demo token and fixture with verified per-owner identities, opt-in project permissions, and an authorized cloud task source. Independently verify data freshness while the laptops are offline. The existing Mac Reminders exporter still needs the Mac to run.
