#!/usr/bin/env python3
"""ASSIGNMENT 03 — learn Redis, then implement its repository.

1. Understand: Redis is a separate server, not a Python dictionary.
2. Explore: run PING, SET, GET, and DEL from practice.sh first.
3. Implement: complete save() and get() below using JSON strings.
4. Verify: compare API/Redis results and check restarts using practice.sh.

PROVIDED: Redis client setup, repository wiring, and API routes from assignment 02.
YOUR WORK: implement the two storage methods. Keep everything in this file.
No tasks.json or local dictionary: Redis owns the stored tasks.

Start Redis with practice.sh before running the app. Startup checks the connection.
GET / and input validation work already. Valid POST /tasks and GET /tasks/<id>
raise NotImplementedError (HTTP 500) until you complete their repository methods.
Stop the previous exercise's API first; this app also uses port 5000.
"""

from uuid import uuid4

import redis
from flask import Flask, request

# Hint for step 3: add `import json` to encode and decode task dictionaries.

OK = 200
CREATED = 201
BAD_REQUEST = 400
NOT_FOUND = 404
UNSUPPORTED_MEDIA_TYPE = 415


class RedisTaskRepository:
    def __init__(self, client: redis.Redis):
        # PROVIDED: keep the client, not a local copy of the tasks.
        self.client = client
        self.prefix = "practice03:task:"

    def save(self, task: dict) -> None:
        # STEP 3A — Save ONE task in Redis.
        # 1. Build a key from self.prefix and task["id"].
        # 2. Convert the dictionary into JSON text. Hint: json.dumps(...).
        # 3. Store the text at that key. Hint: self.client.set(key, value).
        # Do not add an expiry: tasks must remain until explicitly deleted.
        # Let Redis errors propagate; a failed save must not report success.
        # Check: POST returns 201; redis-cli GET shows the task's JSON text.
        # Your code:

        raise NotImplementedError("Step 3A: save a task in Redis")

    def get(self, task_id: str) -> dict | None:
        # STEP 3B — Retrieve ONE task from Redis.
        # 1. Build the same key using self.prefix and task_id.
        # 2. Read it. Hint: self.client.get(key).
        # 3. If Redis returns None, return None to the route.
        # 4. Otherwise, decode the JSON text. Hint: json.loads(...).
        # Check: a saved ID returns the task; an unknown ID returns 404.
        # A connection failure is NOT a missing task: don't convert errors to None.
        # Your code:

        raise NotImplementedError("Step 3B: retrieve a task from Redis")


# PROVIDED — Construct one client and share it across requests.
# 6380 is the HOST port configured by practice.sh (Redis uses 6379 inside Docker).
# decode_responses=True gives Python strings instead of bytes.
# Timeouts limit how long a connection or command may wait.
client = redis.Redis(
    host="localhost",
    port=6380,
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2,
)
repository = RedisTaskRepository(client)
app = Flask(__name__)


# PROVIDED API — focus on the repository methods above.
@app.get("/")
def home():
    return {"message": "Hello, welcome to the task API!"}, OK


@app.post("/tasks")
def create_task():
    # PROVIDED: validation is unchanged from assignment 02.
    if not request.is_json:
        return {"error": "Send Content-Type: application/json."}, UNSUPPORTED_MEDIA_TYPE
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "Send a valid JSON object."}, BAD_REQUEST
    note = data.get("note")
    if not isinstance(note, str) or not note.strip():
        return {"error": "note must be a non-empty string."}, BAD_REQUEST

    # The route prepares the task; the repository decides how to store it.
    task_id = str(uuid4())
    task = {"id": task_id, "note": note.strip()}
    repository.save(task)
    return task, CREATED


@app.get("/tasks/<task_id>")
def get_task(task_id):
    # PROVIDED: the repository returns data; the route chooses the status code.
    task = repository.get(task_id)
    if task is None:
        return {"error": "Task not found."}, NOT_FOUND
    return task, OK


# STEP 4 — Use the restart checks and reflection questions in assignment.pdf.
if __name__ == "__main__":
    # Client construction alone does not verify that Redis is reachable.
    client.ping()
    app.run(port=5000, threaded=False)
