"""Local, single-request responder. Its only data is a fictional task."""
import json
import sys

TASK = {
    "id": "DEMO-01",
    "owner": "Casey",
    "target_date": "2027-01-15",
    "status": "Awaiting sample inspection",
    "updated_at": "2027-01-11T17:00:00Z",
}
QUESTIONS = {
    "who owns the evaluation sample and when is it due": ("owner", "target_date"),
    "who owns the evaluation sample": ("owner",),
    "what is the sample status": ("status",),
}


def answer(request):
    if not isinstance(request, dict) or not all(isinstance(request.get(key), str)
            for key in ("id", "recipient", "task", "question")):
        return {"result": "invalid_request"}
    reply = {"id": request["id"], "sandbox": True}
    if request["recipient"] != "will-demo" or request["task"] != TASK["id"]:
        return dict(reply, result="outside_demo")
    question = " ".join(request["question"].lower().split()).rstrip("?")
    fields = QUESTIONS.get(question)
    if fields is None:
        return dict(reply, result="needs_owner_input")
    return dict(reply, result="answered", responder="will-demo",
                source="Fictional task DEMO-01", updated_at=TASK["updated_at"],
                facts={field: TASK[field] for field in fields})


if __name__ == "__main__":
    try:
        request = json.load(sys.stdin)
    except ValueError:
        request = None
    print(json.dumps(answer(request)))
