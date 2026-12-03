"""Rebuild: uv run --with reportlab python scripts/assignments/build_redis_assignment.py."""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "01-backend-development/practice/03-redis/assignment.pdf"
c = canvas.Canvas(str(OUTPUT), pagesize=A4)
c.setTitle("Assignment 03: Redis basics")


def text(y, value, size=10, bold=False, x=36):
    c.setFillColor(HexColor("#173B58"))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, value)


def highlight(y, value):
    c.setFillColor(HexColor("#FFF2C6"))
    c.roundRect(32, y - 7, 531, 24, 4, fill=1, stroke=0)
    text(y, value, 10, True, 40)


def table(y, rows, widths):
    style = ParagraphStyle("cell", fontName="Helvetica", fontSize=9, leading=12)
    data = [rows[0]] + [[Paragraph(v, style) for v in row] for row in rows[1:]]
    t = Table(data, colWidths=widths)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), HexColor("#173B58")),
                ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#CAD6DF")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#EDF5FA"), HexColor("#FFFFFF")]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    _, h = t.wrap(523, 700)
    t.drawOn(c, 36, y - h)


def box(x, y, w, title, detail):
    c.setFillColor(HexColor("#EDF5FA"))
    c.setStrokeColor(HexColor("#58768A"))
    c.rect(x, y, w, 50, fill=1, stroke=1)
    text(y + 31, title, 11, True, x + 10)
    text(y + 13, detail, 9, False, x + 10)


def arrow(x, xx, y):
    c.setStrokeColor(HexColor("#087E8B"))
    c.line(x, y, xx, y)
    c.line(xx, y, xx - 6, y + 3)
    c.line(xx, y, xx - 6, y - 3)


def command(y, label, line):
    text(y, label, 10, True)
    c.setFillColor(HexColor("#EDF5FA"))
    c.roundRect(36, y - 33, 523, 24, 4, fill=1, stroke=0)
    size = min(9, 503 / c.stringWidth(line, "Courier", 1))
    c.setFont("Courier", size)
    c.setFillColor(HexColor("#173B58"))
    c.drawString(46, y - 24, line)


def link(y, label, url):
    text(y, label, 9)
    c.linkURL(url, (36, y - 2, 559, y + 11), relative=0)


def footer(n):
    text(22, f"Practice 03 | Redis basics                                                  {n}", 9)


text(790, "Assignment 03: Learn Redis", 24, True)
text(766, "Redis is a separate server that stores data in memory, addressed by keys.")
highlight(742, "GOAL: Store and retrieve tasks in Redis through the repository you already know.")
text(710, "What you should know by the end", 13, True)
for y, line in zip(
    [689, 672, 655, 638],
    [
        "1. Explain Redis servers, clients, keys, and values.",
        "2. Start Redis and use PING, SET, GET, and DEL.",
        "3. Store a Python task as JSON text through a Redis repository.",
        "4. Check restart behavior and explain what persistence changes.",
    ],
):
    text(y, line)
text(607, "1. Understand the new storage", 14, True)
box(36, 535, 147, "Python API", "Repository calls redis-py.")
box(224, 535, 147, "Redis server", "Stores keys and values.")
box(412, 535, 147, "Disk volume", "AOF persistence files.")
arrow(187, 220, 560)
arrow(375, 408, 560)
text(515, "Arrows show commands and persistence writes; responses return to the caller.", 9)
text(499, "Redis is outside Python. Stopping your API does not stop Redis.", 10, True)
table(
    482,
    [
        ["Term", "Meaning in this exercise"],
        [
            "<b>Server / client</b>",
            "Redis holds data; redis-cli and the Python redis library send it commands.",
        ],
        [
            "<b>Key / value</b>",
            "A unique name maps to a value: practice03:hello maps to the string Hello Redis.",
        ],
        [
            "<b>Prefix</b>",
            "practice03: groups exercise keys by name; it is not a folder or a security boundary.",
        ],
        [
            "<b>JSON text</b>",
            "Encode a task dictionary as a string. This exercise uses SET/GET, not Redis JSON commands.",
        ],
        [
            "<b>Persistence / TTL</b>",
            "Persistence saves data to disk. TTL expires a key after a time. Task keys have no TTL.",
        ],
    ],
    [130, 393],
)
text(276, "2. Start Redis and try commands", 14, True)
text(256, "Prerequisite: Docker is installed and running. Start from the backend project root.", 10)
text(238, "Open practice.sh: run its Docker setup once, then the commands below.", 10)
command(216, "Check the connection: expect PONG.", "docker exec practice-redis redis-cli PING")
command(
    164,
    "Write: expect OK.",
    'docker exec practice-redis redis-cli SET practice03:hello "Hello Redis"',
)
command(
    112,
    "Read: expect Hello Redis. Then try DEL using practice.sh.",
    "docker exec practice-redis redis-cli GET practice03:hello",
)
link(57, "Read: official Redis quick start", "https://redis.io/docs/latest/get-started/")
link(
    40,
    "Diagram conventions: draw.io flowcharts",
    "https://www.drawio.com/docs/getting-started/basic-flowchart/",
)
footer(1)
c.showPage()
text(790, "3. Connect your Python repository", 22, True)
text(767, "Already learned: routes, validation, JSON, repository methods, and tests.", 10)
text(748, "New here: network storage, JSON strings, and a separate server lifecycle.", 10)
text(716, "Your tasks — implement one at a time", 14, True)
text(694, "A. Start main.py from exercise 02; keep the familiar routes and status codes.", 10)
text(676, "   Put RedisTaskRepository in main.py first. No file I/O or local task dictionary.", 10)
text(658, "B. Create one Redis client: localhost, port 6380, decode_responses=True.", 10)
text(640, "   Set socket_connect_timeout=2 and socket_timeout=2. Verify client.ping().", 10)
text(622, "C. Implement save(task) and get(task_id) using the hints below.", 10)
table(
    608,
    [
        ["Method", "Your implementation must"],
        [
            "<b>save(task)</b>",
            "Use key practice03:task:&lt;id&gt;. Encode the dictionary with json.dumps; store with client.set. Do not set an expiry.",
        ],
        [
            "<b>get(task_id)</b>",
            "Read the same key with client.get. Missing key: return None. Otherwise decode with json.loads and return a dictionary.",
        ],
    ],
    [125, 398],
)
text(480, "D. Connect the routes to this repository; remove file loading and writing.", 10)
text(462, "   Let connection errors propagate for now. A Redis outage is not a missing task.", 10)
text(444, "Files: main.py = your code; practice.sh = commands. No tasks.json is needed.", 10)
text(426, "redis-py is already in pyproject.toml. Installing a client does not start Redis.", 10)
text(394, "4. Check persistence and behavior", 14, True)
text(374, "Create two tasks. Read each through the API and redis-cli; compare the results.", 10)
command(
    352,
    "Replace YOUR_ID with a task ID returned by POST.",
    "docker exec practice-redis redis-cli GET practice03:task:YOUR_ID",
)
text(300, "Restart ONLY Python: both tasks remain because Redis is still running.", 10)
text(282, "Then gracefully restart Redis using practice.sh; wait for PONG and read again.", 10)
text(264, "This setup uses AOF plus a named volume. Redis restarts need persistence.", 10)
text(246, "AOF with its default every-second sync may lose recent writes in a crash.", 10)
text(228, "Reuse exercise 02 HTTP checks. File-specific tests do not apply to Redis.", 10)
text(210, "Optional: try SET ... EX 10 on a demo key; do not expire your task keys.", 10)
highlight(181, "DONE WHEN: Two tasks are visible to both clients and survive the restart checks.")
text(150, "Check your understanding", 14, True)
text(129, "1. What runs inside Python, and what runs in the Redis container?", 10)
text(111, "2. What do SET, GET, and DEL change? What happens for a missing key?", 10)
text(93, "3. Why serialize a task, and why use a practice03:task: prefix?", 10)
text(75, "4. Why is restarting Python different from restarting Redis?", 10)
link(
    51,
    "References: redis-py connection guide",
    "https://redis.io/docs/latest/develop/clients/redis-py/connect/",
)
link(
    36,
    "Persistence: official Redis documentation",
    "https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/",
)
footer(2)
c.save()
print(OUTPUT)
