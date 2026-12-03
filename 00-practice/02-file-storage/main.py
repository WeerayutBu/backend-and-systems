#!/usr/bin/env python3
"""ASSIGNMENT 02 — API routes use a separate storage repository.

1. Setup: create the app and one shared repository.
2. Create: validate the request, generate an ID, and ask the repository to save.
3. Retrieve: ask the repository for a task and choose the HTTP response.
4. Check: use practice.sh and test_task_repository.py.

main.py handles HTTP. task_repository.py owns memory and file storage.
See assignment.pdf for the learning goals and reflection questions.
"""

from pathlib import Path
from uuid import uuid4

from flask import Flask, request
from task_repository import TaskRepository

OK = 200  # Request succeeded.
CREATED = 201  # A new task was created.
BAD_REQUEST = 400  # The client sent invalid input.
NOT_FOUND = 404  # The requested task does not exist.
UNSUPPORTED_MEDIA_TYPE = 415  # The request body must be JSON.

app = Flask(__name__)
TASKS_FILE = Path(__file__).with_name("tasks.json")

# STEP 1 — Load storage once; both task routes share this instance.
repository = TaskRepository(TASKS_FILE)


@app.get("/")
def home():
    return {"message": "Hello, welcome to the task API!"}, OK


@app.post("/tasks")
def create_task():
    # STEP 2 — Request validation stays in the route, as in assignment 01.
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
    # STEP 3 — The repository returns data; the route chooses the status code.
    task = repository.get(task_id)
    if task is None:
        return {"error": "Task not found."}, NOT_FOUND
    return task, OK


# STEP 4 — Run the checks in practice.sh, then answer the PDF's questions.
if __name__ == "__main__":
    # This file store supports one server process handling one request at a time.
    app.run(port=5000, threaded=False)
