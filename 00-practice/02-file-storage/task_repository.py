import json
from pathlib import Path

# STEP 2A — New code for YOU to implement.
# A repository owns its path and dictionary. It does not know about HTTP.
class TaskRepository:
    def __init__(self, path: Path):
        
        # Assignment: store path on self; load saved tasks or start empty.
        # Hint: adapt the PROVIDED loading block below to use instance attributes.
        # Check: a missing file starts empty. Invalid JSON or a non-object raises.
        # Do not overwrite a bad file. Read the file only when constructing.
        # Your code:
    
        self.path = path
        if self.path.exists():
            with self.path.open(encoding="utf-8") as file:
                tasks = json.load(file)
            if not isinstance(tasks, dict):
                raise ValueError("tasks.json must contain a JSON object")
            self.tasks = tasks
        else:
            self.tasks = {}
        
        # raise NotImplementedError("2A: initialize and load the repository")
    

    def save(self, task: dict) -> None:
        # Assignment: save by task["id"] without losing earlier tasks.
        # Hint: adapt the PROVIDED writing block in create_task below.
        # Write updated records to a temporary file, then replace the real file.
        # Update self.tasks only after replacement succeeds. Let errors propagate.
        # Check: two tasks survive reload; a failed save leaves memory unchanged.
        # Your code:

        task_id = task["id"]
        saved_tasks = {**self.tasks, task_id: task}
        
        # write to a temporary file.
        temporary_file = self.path.with_suffix(".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(saved_tasks, file, indent=2)
        
        # replace the real file with the temporary file.
        temporary_file.replace(self.path)
        
        # update the in-memory dictionary only after successful replacement.
        self.tasks[task_id] = task  
        # raise NotImplementedError("2A: save a task")

    def get(self, task_id: str) -> dict | None:
        # Assignment: return the task or None. Do not return a status code.
        # Hint: dictionary.get(key). No file reading is needed here.
        # Check: a saved ID returns the task; an unknown ID returns None.
        # Your code:
        
        if task_id in self.tasks:
            return self.tasks[task_id]
        return None
        # raise NotImplementedError("2A: retrieve a task")
