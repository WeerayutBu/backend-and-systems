"""Repository tests — learn one case at a time.

1. Missing file and unknown ID (implemented below).
2. Save two tasks and retrieve them (next).
3. Create a new repository and reload both tasks.
4. Reject invalid files without changing them.
5. Simulate a failed save and check that data stays unchanged.
"""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from task_repository import TaskRepository


class TestTaskRepository(unittest.TestCase):
    def test_missing_file_and_unknown_id(self):
        with TemporaryDirectory() as folder:
            # Arrange: this file does not exist yet.
            path = Path(folder) / "tasks.json"
            self.assertFalse(path.exists())
            repository = TaskRepository(path)

            # Act: search for an ID we never saved.
            result = repository.get("missing")

            # Assert: an unknown ID should return None.
            self.assertIsNone(result)
