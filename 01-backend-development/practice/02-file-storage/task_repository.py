"""Storage only: load once, save safely, and retrieve from memory.

1. __init__: remember the file path and load existing tasks.
2. save: write to disk before changing the in-memory dictionary.
3. get: return a task or None, without HTTP status codes.
"""

import json
from pathlib import Path


class TaskRepository:
    def __init__(self, path: Path):
        # STEP 1 — Missing file means empty storage; invalid files raise an error.
        self.path = path
        if self.path.exists():
            with self.path.open(encoding="utf-8") as file:
                tasks = json.load(file)
            if not isinstance(tasks, dict):
                raise ValueError("tasks.json must contain a JSON object")
            self.tasks = tasks
        else:
            self.tasks = {}

    def save(self, task: dict) -> None:
        # STEP 2 — Copy the existing tasks and add this task to the new dictionary.
        task_id = task["id"]
        saved_tasks = {**self.tasks, task_id: task}

        # Write a separate file so a failed write does not overwrite saved data.
        temporary_file = self.path.with_suffix(".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(saved_tasks, file, indent=2)
        temporary_file.replace(self.path)

        # If writing or replacing raises, this line is never reached.
        self.tasks[task_id] = task

    def get(self, task_id: str) -> dict | None:
        # STEP 3 — Read from memory. The route handles the missing-task response.
        if task_id in self.tasks:
            return self.tasks[task_id]
        return None
