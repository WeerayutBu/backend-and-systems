#!/usr/bin/env python3
"""ASSIGNMENT 02 — extract storage, one step at a time.

1. Identify what belongs to the API and what belongs to storage.
2A. Implement TaskRepository below using the provided storage code as a reference.
2B. Create one repository at startup and connect both task routes to it.
2C. Move the working class into task_repository.py and import it here.
3. Write isolated tests in test_task_repository.py (see assignment.pdf).
4. Answer the understanding questions at the end of assignment.pdf.

PROVIDED: working API and file storage from assignment 01.
YOUR WORK: replace the provided storage with the repository, preserving behavior.
Initially the app uses the old storage. The unfinished class is not connected.
Calling an unfinished method raises NotImplementedError; this is intentional.
Passing the HTTP checks alone does not mean the refactor is finished.

Start with 2A: __init__. Stay in this file until the class works.
Use practice.sh for checks. Stop exercise 01 before starting this app.
"""

import json
from pathlib import Path
from uuid import uuid4

from flask import Flask, request

OK = 200  # Request succeeded.
CREATED = 201  # A new task was created.
BAD_REQUEST = 400  # The client sent invalid input.
NOT_FOUND = 404  # The requested task does not exist.
UNSUPPORTED_MEDIA_TYPE = 415  # The request body must be JSON.

from task_repository import TaskRepository

app = Flask(__name__)
TASKS_FILE = Path(__file__).with_name("tasks.json")

# STEP 2B — After finishing the methods:
# Create ONE repository here using TASKS_FILE. Replace the old loading block.
# Hint: constructing an object calls __init__. Keep the instance in repository.
# Your code:

# PROVIDED storage from 01 — move this behavior into __init__, then remove it.
# if TASKS_FILE.exists():
#     with TASKS_FILE.open(encoding="utf-8") as file:
#         tasks = json.load(file)
#     if not isinstance(tasks, dict):
#         raise ValueError("tasks.json must contain a JSON object")
# else:
#     tasks = {}

repository = TaskRepository(TASKS_FILE)



# PROVIDED API behavior from 01 — keep validation and responses unchanged.
@app.get("/")
def home():
    return {"message": "Hello, welcome to the task API! on (02-file-storage)"}, OK


@app.post("/tasks")
def create_task():
    if not request.is_json:
        return {"error": "Send Content-Type: application/json."}, UNSUPPORTED_MEDIA_TYPE
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "Send a valid JSON object."}, BAD_REQUEST
    note = data.get("note")
    if not isinstance(note, str) or not note.strip():
        return {"error": "note must be a non-empty string."}, BAD_REQUEST

    task_id = str(uuid4())
    task = {"id": task_id, "note": note.strip()}
    # STEP 2B — Replace the PROVIDED writing block with a call to repository.save.
    # Keep ID generation, trimming, and the HTTP return in this route.
    # Your code:
    repository.save(task)

    """
    saved_tasks = {**tasks, task_id: task}
    temporary_file = TASKS_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(saved_tasks, file, indent=2)
    temporary_file.replace(TASKS_FILE)
    tasks[task_id] = task
    """
    
    return task, CREATED


@app.get("/tasks/<task_id>")
def get_task(task_id):
    # STEP 2B — Replace the lookup with repository.get(task_id).
    # Keep the None check and HTTP response in this route.
    # Your code:
    """ 
    task = tasks.get(task_id)
    """
    task = repository.get(task_id)

    if task is None:
        return {"error": "Task not found."}, NOT_FOUND
    return task, OK


# STEP 2C — Only after the class and routes work:
# Move TaskRepository and its storage imports to task_repository.py.
# Import it here; remove unused storage imports and the old global dictionary.
# Finish: routes contain no file I/O, and the repository does not import Flask.

# STEP 3 — Create test_task_repository.py after extraction.
# Import only the repository. Use unittest and TemporaryDirectory.
# Test missing files, unknown IDs, two tasks after reload, invalid files,
# and failed replacement leaving the file and memory unchanged.
# Hint for failure testing: unittest.mock.patch.

# STEP 4 — Answer the questions in assignment.pdf in your own words.

if __name__ == "__main__":
    app.run(port=5000, threaded=False)
