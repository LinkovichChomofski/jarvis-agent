# Cloud pilot for the fictional task

Build from the repository root: `docker build -f sandbox/cloud/Dockerfile -t jarvis-pilot .`. Deploy the container behind HTTPS on an approved host. Configure JARVIS_PILOT_TOKEN in the host secret store with a randomly generated secret of at least 32 characters. Configure the calling integration through its credential store. Use this single-caller credential only for this fictional pilot.

POST /ask using Authorization: Bearer <pilot secret> and a JSON body containing id (a fresh request ID), recipient (will-demo), task (DEMO-01), and question (Who owns the evaluation sample and when is it due?). The responder echoes the ID and returns the fictional task fields.

The HTTP service is one half of the test. Register a supported authenticated cloud action or remote MCP adapter that can invoke it from the owner's Dot. A generic HTTP endpoint alone does not register a Dot tool. Verify this in the actual work workspace before provisioning a production service. With both laptops offline, ask from mobile, compare the fresh ID with the cloud run, test a denied caller and an out-of-scope task. Use platform logs that omit tokens and question bodies.

For real colleagues replace the demo token and fixture with verified per-owner identities, opt-in project permissions, and an authorized cloud task source. Independently verify data freshness while the laptops are offline. The existing Mac Reminders exporter still needs the Mac to run.

## Phone test with the laptop closed

The public repo includes a manual GitHub Actions workflow, **Jarvis phone pilot**. It runs one fixed fictional question using the standard hosted Linux runner. It uses no external model, repository secrets or persistent server. It skips the job unless the event identifies the repo as public and the caller as the repo owner. Run summaries and logs are public. The temporary HTTP listener is private to the runner.

Once the workflow is on the default branch, close the laptop. From your phone ask Dot to open the GitHub Actions workflow in its cloud environment, dispatch a fresh run on main, wait for completion, and return the run link, request ID, owner and due date. Verify the receipt in the run summary. If dispatch is unavailable, a manual phone-browser run tests the cloud responder alone. A successful Dot dispatch proves the GitHub route; a directly callable always-on service is a separate milestone.
