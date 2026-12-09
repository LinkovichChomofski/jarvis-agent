"""WSGI entry point for the fictional responder. Requires authenticated hosting."""
import json
import os
from secrets import compare_digest
from sandbox.responder import answer


def application(environ, start_response):
    def respond(status, value):
        body = json.dumps(value).encode()
        start_response(status, [("Content-Type", "application/json"),
                                ("Cache-Control", "no-store"),
                                ("Content-Length", str(len(body)))])
        return [body]

    if environ.get("PATH_INFO") != "/ask":
        return respond("404 Not Found", {"error": "unknown path"})
    if environ.get("REQUEST_METHOD") != "POST":
        return respond("405 Method Not Allowed", {"error": "POST required"})
    token = os.environ.get("JARVIS_PILOT_TOKEN", "")
    header = environ.get("HTTP_AUTHORIZATION", "").encode()
    if len(token) < 32 or not compare_digest(header, ("Bearer " + token).encode()):
        return respond("401 Unauthorized", {"error": "unauthorized"})
    try:
        length = int(environ.get("CONTENT_LENGTH") or 0)
        if not 0 < length <= 8192:
            return respond("400 Bad Request", {"error": "invalid request size"})
        reply = answer(json.loads(environ["wsgi.input"].read(length)))
    except (ValueError, RecursionError):
        return respond("400 Bad Request", {"error": "invalid JSON"})
    return respond("400 Bad Request" if reply["result"] == "invalid_request" else "200 OK", reply)
