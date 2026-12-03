#!/usr/bin/env bash
# ASSIGNMENT 02 — REGRESSION CHECKS
# These requests are reused from 01 to prove the refactor preserves behavior.
# They pass on the PROVIDED baseline too; they do not verify class extraction.
# Stop exercise 01 first: both apps use port 5000.
# Run once before editing, then again after connecting the repository.
# Copy one command at a time into your terminal. Don't run this whole file.
# Start in the backend project folder.
# Test numbers are the order to try requests, not the learning steps in main.py.


# START — Run your API in terminal 1
# Keep it running. Open terminal 2 for the tests below.

uv run python 00-practice/02-file-storage/main.py


# TEST 1 — Is the API running?
# You should see: 200 OK and your greeting.

curl -i http://127.0.0.1:5000/


# TEST 2 — Save your first note
# You should see: 201 Created, an id, and your note.
# Copy the id — you'll use it in the next test.

curl -i http://127.0.0.1:5000/tasks -H 'Content-Type: application/json' -d '{"note": "My first note"}'


# TEST 3 — Read your note
# Replace YOUR_ID with the id you copied, then run the command.
# You should see: 200 OK and the same note.

curl -i http://127.0.0.1:5000/tasks/YOUR_ID


# TEST 4 — What if the task doesn't exist?
# You should see: 404 Not Found and an error message.

curl -i http://127.0.0.1:5000/tasks/missing


# TEST 5 — What if you forget the note?
# You should see: 400 Bad Request and an error message.

curl -i http://127.0.0.1:5000/tasks -H 'Content-Type: application/json' -d '{}'


# TEST 6 — Does your note survive a restart?
# In terminal 1: press Ctrl+C, then run the START command again.
# In terminal 2: repeat test 3 using your original id.
# You should still see your note. Open tasks.json to see where it was saved.


# TRY IT YOURSELF
# Change the note in test 2 and save another task.
# Can you retrieve both notes using their different IDs?
# What happens if you send {"note": ""} or {"note": 123}?


# CURL CHEAT SHEET
# -i   Show the HTTP status and headers along with the response.
# -H   Tell the API that you're sending JSON.
# -d   Send a request body; curl uses POST when you include this option.
# Without -d, these commands use GET to read data.


# NEW CHECK — Only after extraction and writing test_task_repository.py.
# Stop the server; repository tests run without Flask.
# Expect your tests to pass. "Ran 0 tests" is not a completed assignment.
uv run python -m unittest discover -s 00-practice/02-file-storage -p "test_*.py"

# Finish: inspect main.py. Routes must contain no JSON-file reads or writes.
# Answer the understanding questions in assignment.pdf.
