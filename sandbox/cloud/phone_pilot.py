"""One fictional HTTP exchange on an ephemeral GitHub-hosted runner."""
import json
import os
import secrets
import threading
import uuid
from urllib.request import Request, urlopen
from wsgiref.simple_server import make_server

from sandbox.cloud.app import application


def main():
    request_id = str(uuid.uuid4())
    payload = {"id": request_id, "recipient": "will-demo", "task": "DEMO-01",
               "question": "Who owns the evaluation sample and when is it due?"}
    token = secrets.token_urlsafe(32)
    os.environ["JARVIS_PILOT_TOKEN"] = token
    with make_server("127.0.0.1", 0, application) as server:
        thread = threading.Thread(target=server.handle_request, daemon=True)
        thread.start()
        request = Request(f"http://127.0.0.1:{server.server_port}/ask",
                          data=json.dumps(payload).encode(), headers={
                              "Content-Type": "application/json", "Authorization": "Bearer " + token})
        with urlopen(request, timeout=5) as response:
            reply = json.load(response)
        thread.join(timeout=5)
    if reply.get("id") != request_id or reply.get("result") != "answered" or not reply.get("sandbox"):
        raise RuntimeError("Invalid sandbox receipt")
    print("### Fictional responder receipt")
    print(f"\nRun ID: {os.environ.get('GITHUB_RUN_ID', 'local')}\n")
    print(f"Request ID: {request_id}\n")
    print(f"Source: {reply['source']} via {reply['responder']}\n")
    print(f"Owner: {reply['facts']['owner']} · Target: {reply['facts']['target_date']}")


if __name__ == "__main__":
    main()
