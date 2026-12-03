"""Rebuild with: uv run --with reportlab python scripts/assignments/build_storage_assignment.py."""

import re
from math import atan2, cos, sin
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "01-backend-development/practice/02-file-storage/assignment.pdf"
c = canvas.Canvas(str(OUTPUT), pagesize=A4)
c.setTitle("Assignment 02: Extract file storage")


KEY_TERMS = (
    "TaskRepository",
    "Instance state",
    "Repository contract",
    "Isolated test",
    "Regression check",
    "self.path",
    "self.tasks",
    "temporary files",
    "TemporaryDirectory",
    "unittest.mock.patch",
    "no Flask imports",
    "before updating memory",
    "one repository at startup",
    "no file I/O",
    "no HTTP responses",
    "remains unchanged",
    "remain unchanged",
    "without starting Flask",
    "raises an error",
)
TERM_PATTERN = re.compile("(" + "|".join(re.escape(t) for t in KEY_TERMS) + ")")


def text(y, value, size=10, bold=False, x=36):
    c.setFillColor(HexColor("#173B58"))
    if bold:
        c.setFont("Helvetica-Bold", size)
        c.drawString(x, y, value)
        return
    for part in TERM_PATTERN.split(value):
        font = "Helvetica-Bold" if part in KEY_TERMS else "Helvetica"
        c.setFont(font, size)
        c.drawString(x, y, part)
        x += c.stringWidth(part, font, size)


def highlight(y, value):
    c.setFillColor(HexColor("#FFF2C6"))
    c.roundRect(32, y - 7, 531, 24, 4, fill=1, stroke=0)
    text(y, value, 10, True, x=40)


def footer(n):
    text(
        22, f"Practice 02 | Storage refactoring                                             {n}", 9
    )


def action(x, y, w, label, end=False):
    c.setFillColor(HexColor("#EDF5FA"))
    c.setStrokeColor(HexColor("#58768A"))
    if end:
        c.roundRect(x, y, w, 32, 16, fill=1, stroke=1)
    else:
        c.rect(x, y, w, 32, fill=1, stroke=1)
    c.setFillColor(HexColor("#173B58"))
    c.setFont("Helvetica", 9)
    c.drawCentredString(x + w / 2, y + 12, label)


def arrow(x, y, xx, yy):
    c.setStrokeColor(HexColor("#087E8B"))
    c.setLineWidth(1)
    c.line(x, y, xx, yy)
    a = atan2(yy - y, xx - x)
    for d in [-0.5, 0.5]:
        c.line(xx, yy, xx - 6 * cos(a + d), yy - 6 * sin(a + d))


def table(y, rows, widths):
    style = ParagraphStyle("cell", fontName="Helvetica", fontSize=9, leading=12)
    values = [rows[0]] + [
        [Paragraph(TERM_PATTERN.sub(r"<b>\1</b>", v), style) for v in row] for row in rows[1:]
    ]
    t = Table(values, colWidths=widths)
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


def command(y, label, value):
    text(y, label, 10, True)
    c.setFillColor(HexColor("#EDF5FA"))
    c.roundRect(36, y - 34, 523, 24, 4, fill=1, stroke=0)
    size = min(9, 503 / c.stringWidth(value, "Courier", 1))
    c.setFillColor(HexColor("#173B58"))
    c.setFont("Courier", size)
    c.drawString(46, y - 25, value)


text(790, "Assignment 02: Extract file storage", 23, True)
text(766, "A repository is a class that owns saving and retrieving data for the API.")
highlight(742, "GOAL: Move storage into a class without changing API behavior.")
text(709, "What you should know by the end", 13, True)
for y, line in zip(
    [689, 672, 655, 638],
    [
        "1. Explain which responsibilities belong to the API and the repository.",
        "2. Build and connect a storage class, then extract it into its own file.",
        "3. Test the repository without starting Flask.",
        "4. Explain the design and predict what happens when storage fails.",
    ],
):
    text(y, line)
text(605, "1. Separate responsibilities", 14, True)
text(585, "Follow one valid POST request (same Python process, not separate services).", 10)
action(36, 532, 72, "Request", True)
action(128, 532, 135, "API: validate + ID")
action(283, 532, 156, "Repository: save task")
action(459, 532, 100, "Return 201", True)
for x, xx in [(108, 128), (263, 283), (439, 459)]:
    arrow(x, 548, xx, 548)
text(511, "The repository writes tasks.json. GET uses its in-memory dictionary.", 10)
text(494, "Actions are rectangles; rounded boxes mark start/end. File errors propagate.", 9)
text(477, "Diagram reference: draw.io basic flowchart tutorial", 9)
c.linkURL(
    "https://www.drawio.com/docs/getting-started/basic-flowchart/", (36, 474, 300, 488), relative=0
)
table(
    462,
    [
        ["Keep in the API", "Move into TaskRepository"],
        ["Parse requests, validate and trim notes.", "Load JSON and own the tasks dictionary."],
        [
            "Generate IDs and choose HTTP responses.",
            "Save tasks and retrieve by ID; no Flask imports.",
        ],
    ],
    [261, 262],
)
text(365, "2. Build, connect, then extract", 14, True)
text(344, "Start: copy exercise 01 main.py and practice.sh into this folder. Update paths.", 10)
text(327, "Do not copy its task data. Stop the other server before starting this exercise.", 10)
text(304, "A. Build TaskRepository in main.py first. Keep the path and tasks on self.", 10, True)
table(
    293,
    [
        ["Method to implement", "Required behavior / hint"],
        [
            "__init__(self, path: Path)",
            "Load once; missing file means empty. Invalid JSON or non-object: raise without replacing it.",
        ],
        [
            "save(self, task: dict) -> None",
            'Key by task["id"]. Write updated records to a temporary file; replace JSON before updating memory.',
        ],
        [
            "get(self, task_id: str) -> dict | None",
            "Return the saved task, or None. Use the instance dictionary.",
        ],
    ],
    [222, 301],
)
text(142, "B. Construct one repository at startup. Routes call save(task) and get(task_id).", 10)
text(124, "C. Once understood, move the class to task_repository.py and import it.", 10)
text(106, "Check: routes contain no file I/O; repository methods return no HTTP responses.", 10)
text(81, "Files: main.py = API; task_repository.py = storage; practice.sh = manual checks.", 9)
text(64, "Later: test_task_repository.py = isolated tests; tasks.json = generated data.", 9)
text(47, "Keep JSON format unchanged. Use one process with threaded=False.", 9)
footer(1)
c.showPage()
text(790, "3. Test storage without Flask", 23, True)
text(766, "Already learned in 01: routes, validation, status codes, and JSON persistence.", 10)
text(747, "New here: isolate that storage behind a class and test it independently.", 10)
text(710, "New concepts", 13, True)
table(
    696,
    [
        ["Concept", "What it means here"],
        ["Instance state", "self.path and self.tasks belong to one repository object."],
        ["Repository contract", "save(task) stores a task; get(id) returns a task or None."],
        ["Isolated test", "Import only TaskRepository; use temporary files, not the running API."],
        ["Regression check", "Repeat exercise 01 checks to prove the refactor preserved behavior."],
    ],
    [145, 378],
)
text(550, "Your task: write test_task_repository.py", 13, True)
text(529, "Use unittest and TemporaryDirectory. Import the extracted class, not main.py.", 10)
table(
    513,
    [
        ["Test to write", "Expected result"],
        ["Start with a missing file", "The repository starts empty; get(unknown_id) returns None."],
        ["Save two different tasks", "Both are returned unchanged by their IDs."],
        [
            "Create a second instance on the same file",
            "Both saved tasks are loaded without starting Flask.",
        ],
        [
            "Use invalid JSON or a JSON list",
            "Initialization raises an error; the file remains unchanged.",
        ],
        [
            "Simulate a failed file replacement",
            "save raises; both the saved file and in-memory tasks remain unchanged.",
        ],
    ],
    [230, 293],
)
text(313, "Hint: use unittest.mock.patch to simulate the replacement failure.", 10)
command(
    285,
    "After writing the tests: run from the repository root.",
    'uv run python -m unittest discover -s 01-backend-development/practice/02-file-storage -p "test_*.py"',
)
text(224, "Final regression check", 12, True)
text(205, "Run the copied exercise 01 worksheet against this exercise; keep the same results.", 10)
highlight(
    178,
    "DONE WHEN: API behavior matches 01, storage tests pass, and file I/O is in the repository.",
)
text(145, "4. Check your understanding", 14, True)
text(123, "1. Which responsibilities moved, and which stayed in the API?", 10)
text(104, "2. Why create one repository at startup rather than one per request?", 10)
text(85, "3. What should happen to memory and disk if replacing the file fails?", 10)
text(66, "4. Which tests show clients see no change? Which part would Redis replace?", 10)
text(43, "Submit your code, manual test results, repository tests, and your answers.", 9)
footer(2)
c.save()
print(OUTPUT)
