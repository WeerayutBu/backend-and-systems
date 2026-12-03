#!/usr/bin/env python3
"""BASIC API — read this file from top to bottom.

Setup: import tools, define status codes, create the app, and load saved tasks.
1. Home: return a greeting.
2. Read: accept a JSON request body.
3. Validate: require a non-empty note.
4. Save: create a task and write it to tasks.json.
5. Retrieve: return a saved task or a 404 error.
Run: start the server on port 5000.

Request flow: client → route → read or save tasks → response.
Tasks are saved to JSON and survive a server restart, as described in assignment.pdf.
Use practice.sh to try each request one at a time.
"""

import json
from pathlib import Path
from uuid import uuid4

from flask import Flask, request

# HTTP status codes describe the result of a request.
OK = 200  # Request succeeded.
CREATED = 201  # A new task was created.
BAD_REQUEST = 400  # The client sent invalid input.
NOT_FOUND = 404  # The requested task does not exist.
UNSUPPORTED_MEDIA_TYPE = 415  # The request body must be JSON.

app = Flask(__name__)
TASKS_FILE = Path(__file__).with_name("tasks.json")

# SETUP ASSIGNMENT: Load tasks from tasks.json if it exists.
# Otherwise, start with an empty dictionary.
# Hint: json.load(file) converts saved JSON into Python data.
# Check: restart the app and retrieve a task you created earlier.
# Invalid files raise an error rather than erase saved data.
if TASKS_FILE.exists():
    with TASKS_FILE.open(encoding="utf-8") as file:
        tasks = json.load(file)
    if not isinstance(tasks, dict):
        raise ValueError("tasks.json must contain a JSON object")
else:
    tasks = {}


@app.get("/")
def home():
    # STEP 1 — Return a greeting.
    # Assignment: return a dictionary with a "message" key and status OK.
    # Hint: Flask converts dictionary responses into JSON automatically.
    # Check: GET / should return 200 and your greeting.
    # Your code:
    return {"message": "Hello, welcome to the task API!"}, OK


@app.post("/tasks")
def create_task():
    # STEP 2 — Read the request.
    # Assignment: require JSON, then read the body into data.
    # Hint: request.is_json checks the content type.
    # request.get_json(silent=True) returns None for invalid JSON.
    # Check: send a request without a JSON content type; expect 415.
    # Your code:
    if not request.is_json:
        return {"error": "Send Content-Type: application/json."}, UNSUPPORTED_MEDIA_TYPE
    data = request.get_json(silent=True)

    # STEP 3 — Validate the note.
    # Assignment: require a dictionary containing a non-empty string note.
    # Hint: use isinstance(), data.get("note"), and note.strip().
    # Return an error dictionary and BAD_REQUEST for invalid input.
    # Check: {}, [], and {"note": " "} should each return 400.
    # Your code:
    if not isinstance(data, dict):
        return {"error": "Send a valid JSON object."}, BAD_REQUEST
    note = data.get("note")
    if not isinstance(note, str) or not note.strip():
        return {"error": "note must be a non-empty string."}, BAD_REQUEST

    # STEP 4 — Create and save a task.
    # Assignment: generate an ID and build a task with "id" and "note" keys.
    # Save all tasks to disk, then add the task to memory and return CREATED.
    # Hint: str(uuid4()) generates an ID; json.dump() writes JSON.
    # Check: a valid POST returns 201 and the task appears in tasks.json.
    # Your code:
    task_id = str(uuid4())
    task = {"id": task_id, "note": note.strip()}
    saved_tasks = {**tasks, task_id: task}
    # Replace the file only after the new contents have been written.
    temporary_file = TASKS_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(saved_tasks, file, indent=2)
    temporary_file.replace(TASKS_FILE)
    tasks[task_id] = task
    return task, CREATED


@app.get("/tasks/<task_id>")
def get_task(task_id):
    # STEP 5 — Retrieve a task.
    # Assignment: find task_id in tasks and return the saved task with OK.
    # If it does not exist, return an error dictionary and NOT_FOUND.
    # Hint: tasks.get(task_id) returns None when the key is missing.
    # Check: a saved ID returns 200; an unknown ID returns 404.
    # Your code:
    task = tasks.get(task_id)
    if task is None:
        return {"error": "Task not found."}, NOT_FOUND
    return task, OK


if __name__ == "__main__":
    # One request at a time keeps this simple file store consistent.
    app.run(port=5000, threaded=False)

# After testing, answer the reflection questions in assignment.pdf.
