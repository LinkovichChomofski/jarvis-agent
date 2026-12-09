"""Call the simulated colleague in a separate local process."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time
import uuid


def ask(question, recipient="will-demo", task="DEMO-01"):
    request = {"id": str(uuid.uuid4()), "question": question, "recipient": recipient, "task": task}
    started = time.perf_counter()
    run = subprocess.run([sys.executable, str(Path(__file__).with_name("responder.py"))],
                         input=json.dumps(request), text=True, capture_output=True, timeout=3, check=True)
    reply = json.loads(run.stdout)
    if reply.get("id") != request["id"]:
        raise ValueError("Responder returned a different request ID")
    reply["round_trip_ms"] = round((time.perf_counter() - started) * 1000, 1)
    return reply


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--recipient", default="will-demo")
    parser.add_argument("--task", default="DEMO-01")
    args = parser.parse_args()
    print(json.dumps(ask(args.question, args.recipient, args.task), indent=2))
