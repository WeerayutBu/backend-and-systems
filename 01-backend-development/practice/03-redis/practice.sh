#!/usr/bin/env bash
# ASSIGNMENT 03 — Run ONE command at a time from the backend project root.
# Prerequisite: Docker installed and its daemon running.
# redis-py is already listed in the shared pyproject.toml.

# 1. START REDIS — Run this once to create the exercise container.
# Host port 6380 connects to Redis port 6379 inside the container.
# The named volume keeps Redis files; --appendonly enables persistence.
docker run -d --name practice-redis -p 127.0.0.1:6380:6379 -v practice-redis:/data redis:8 redis-server --appendonly yes

# On later sessions, start the SAME container instead of running docker run again.
docker start practice-redis

# 2. TRY COMMANDS — Expect PONG. If Redis is still starting, retry shortly.
docker exec practice-redis redis-cli PING

# Save a string. Expect OK.
docker exec practice-redis redis-cli SET practice03:hello "Hello Redis"

# Read it. Expect "Hello Redis".
docker exec practice-redis redis-cli GET practice03:hello

# Delete only this practice key. Expect 1; GET afterward returns (nil).
docker exec practice-redis redis-cli DEL practice03:hello
docker exec practice-redis redis-cli GET practice03:hello

# 3. CONNECT FROM PYTHON — Expect True. This is a connection check, not your solution.
uv run python -c 'import redis; r = redis.Redis(host="localhost", port=6380, decode_responses=True); print(r.ping())'

# 4. AFTER IMPLEMENTING main.py — Stop the API from exercise 02 first.
# Keep this server running in terminal 1. Use terminal 2 for the commands below.
uv run python 01-backend-development/practice/03-redis/main.py

# Create a task. Expect 201; copy its id.
curl -i http://127.0.0.1:5000/tasks -H 'Content-Type: application/json' -d '{"note":"Learn Redis"}'

# Replace YOUR_ID in BOTH commands. Expect the same task through both clients.
curl -i http://127.0.0.1:5000/tasks/YOUR_ID
docker exec practice-redis redis-cli GET practice03:task:YOUR_ID

# Missing task: expect 404. Reuse the other HTTP checks from assignment 02.
curl -i http://127.0.0.1:5000/tasks/missing

# Restart ONLY your API (Ctrl+C, then start main.py again).
# Read the same task ID: it should still be present in Redis.

# Now restart Redis gracefully. Retry PING until you receive PONG.
# Read the same ID after recovery: AOF and the named volume preserve this data.
docker restart practice-redis
docker exec practice-redis redis-cli PING

# OPTIONAL — Expiration is a separate demo; task keys must NOT expire.
docker exec practice-redis redis-cli SET practice03:demo "temporary" EX 10
docker exec practice-redis redis-cli TTL practice03:demo
# TTL: seconds left; -1 = no expiry; -2 = missing. After 10 seconds, GET is (nil).
docker exec practice-redis redis-cli GET practice03:demo

# FINISH — Stop Redis when done. The container and volume remain for next time.
docker stop practice-redis

# TRY IT: explain which process stores the task and why two clients see the same data.
