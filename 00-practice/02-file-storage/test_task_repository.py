"""Read one test at a time, from top to bottom.

Each test: PREPARE some data → DO something → CHECK the result.
TemporaryDirectory creates a test folder and deletes it after the with block.
Your real tasks.json is never used.

Checks used below:
  assertEqual(actual, expected) — the values must match.
  assertIsNone(value)           — the value must be None (nothing found).
  assertFalse(value)            — the value must be False.
  assertRaises(ErrorType)       — the code must raise that error.

Start with tests 1 and 2. Test 6 introduces mocking: simulating a failure.
"""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from task_repository import TaskRepository


# unittest discovers methods whose names start with test_.
class TestTaskRepository(unittest.TestCase):
    def test_1_missing_file_and_unknown_id(self):
        with TemporaryDirectory() as folder:
            # PREPARE: a path to a file that does not exist yet.
            path = Path(folder) / "tasks.json"
            self.assertFalse(path.exists())
            repository = TaskRepository(path)

            # DO: look for a task we never saved.
            result = repository.get("missing")

            # CHECK: storage starts empty and the task is not found.
            self.assertEqual(repository.tasks, {})
            self.assertIsNone(result)

    def test_2_save_two_tasks(self):
        with TemporaryDirectory() as folder:
            # PREPARE: an empty repository and two example tasks.
            path = Path(folder) / "tasks.json"
            repository = TaskRepository(path)
            first = {"id": "task-1", "note": "First note"}
            second = {"id": "task-2", "note": "Second note"}

            # DO: save both tasks.
            repository.save(first)
            repository.save(second)

            # CHECK: the second save did not erase the first task.
            self.assertEqual(repository.get("task-1"), first)
            self.assertEqual(repository.get("task-2"), second)

    def test_3_reload_two_tasks(self):
        with TemporaryDirectory() as folder:
            # PREPARE: save two tasks to a temporary file.
            path = Path(folder) / "tasks.json"
            repository = TaskRepository(path)
            first = {"id": "task-1", "note": "First note"}
            second = {"id": "task-2", "note": "Second note"}
            repository.save(first)
            repository.save(second)

            # DO: create a NEW repository using the same file, like a restart.
            reloaded = TaskRepository(path)

            # CHECK: both tasks were loaded from disk.
            self.assertEqual(reloaded.get("task-1"), first)
            self.assertEqual(reloaded.get("task-2"), second)

    def test_4_reject_broken_json(self):
        with TemporaryDirectory() as folder:
            # PREPARE: write incomplete JSON and remember the file contents.
            path = Path(folder) / "tasks.json"
            path.write_text('{"unfinished":', encoding="utf-8")
            before = path.read_bytes()

            # DO + CHECK: loading broken JSON must raise an error.
            with self.assertRaises(json.JSONDecodeError):
                TaskRepository(path)

            # CHECK: loading did not overwrite the broken file.
            self.assertEqual(path.read_bytes(), before)

    def test_5_reject_a_json_list(self):
        with TemporaryDirectory() as folder:
            # PREPARE: a list is valid JSON, but we require a dictionary.
            path = Path(folder) / "tasks.json"
            path.write_text("[]", encoding="utf-8")
            before = path.read_bytes()

            # DO + CHECK: reject the wrong structure.
            with self.assertRaises(ValueError):
                TaskRepository(path)

            # CHECK: the original file is still unchanged.
            self.assertEqual(path.read_bytes(), before)

    def test_6_failed_save_preserves_data(self):
        with TemporaryDirectory() as folder:
            # PREPARE: save one task successfully.
            path = Path(folder) / "tasks.json"
            repository = TaskRepository(path)
            original = {"id": "task-1", "note": "Already saved"}
            new_task = {"id": "task-2", "note": "Must not be saved"}
            repository.save(original)
            before = path.read_bytes()

            # DO: patch temporarily makes Path.replace raise an OSError.
            # assertRaises checks that save reports the error to its caller.
            with (
                patch.object(Path, "replace", side_effect=OSError("Save failed")),
                self.assertRaises(OSError),
            ):
                repository.save(new_task)

            # CHECK: only the original task remains, in memory and on disk.
            # The real Path.replace method has been restored automatically.
            self.assertEqual(repository.tasks, {"task-1": original})
            self.assertIsNone(repository.get("task-2"))
            self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
