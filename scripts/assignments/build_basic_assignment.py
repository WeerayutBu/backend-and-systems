"""Rebuild: uv run --with reportlab python scripts/assignments/build_basic_assignment.py."""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

W, H = A4
output = Path(__file__).resolve().parents[2] / "01-backend-development/practice/01-basic-api/assignment.pdf"
c = canvas.Canvas(str(output), pagesize=A4)
c.setPageRotation(0)
c.setTitle("Assignment 01 — Build a note API")


def text(x, y, s, size=11, bold=False):
    c.setFillColor(HexColor("#173B58"))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, s)


def highlight(y, label):
    c.setFillColor(HexColor("#FFF2C6"))
    c.roundRect(32, y - 7, 531, 24, 4, fill=1, stroke=0)
    text(40, y, label, 10, True)


def box(x, y, w, title, detail):
    c.setFillColor(HexColor("#EDF5FA"))
    c.roundRect(x, y, w, 62, 8, fill=1, stroke=0)
    text(x + 12, y + 39, title, 12, True)
    text(x + 12, y + 19, detail, 10)


def arrow(x, y, xx, yy):
    import math

    c.setStrokeColor(HexColor("#087E8B"))
    c.setLineWidth(1.5)
    c.line(x, y, xx, yy)
    a = math.atan2(yy - y, xx - x)
    for d in [-0.5, 0.5]:
        c.line(xx, yy, xx - 7 * math.cos(a + d), yy - 7 * math.sin(a + d))


def footer(n):
    text(36, 25, f"Practice 01 | Basic API                                               {n}", 9)


text(36, 790, "Assignment 01: Your first note API", 22, True)
text(36, 765, "An API lets a client send requests to a server and receive responses.", 11)
highlight(745, "GOAL: Save notes, retrieve them by ID, and keep them after a restart.")
text(36, 713, "What you should know by the end", 13, True)
text(36, 694, "1. Trace a request from the client to the API response.", 10)
text(36, 677, "2. Validate, save, and retrieve a note using Flask and JSON.", 10)
text(36, 660, "3. Explain the HTTP status codes returned by the API.", 10)
text(36, 643, "4. Test successful requests, errors, and persistence after restart.", 10)
text(36, 626, "5. Explain why the code works in your own words.", 10)


def shape(x, y, w, h, label, kind="process"):
    c.setStrokeColor(HexColor("#58768A"))
    c.setFillColor(HexColor("#EDF5FA"))
    c.setLineWidth(1)
    if kind == "decision":
        path = c.beginPath()
        path.moveTo(x + w / 2, y + h)
        path.lineTo(x + w, y + h / 2)
        path.lineTo(x + w / 2, y)
        path.lineTo(x, y + h / 2)
        path.close()
        c.drawPath(path, fill=1, stroke=1)
    elif kind == "end":
        c.roundRect(x, y, w, h, h / 2, fill=1, stroke=1)
    else:
        c.rect(x, y, w, h, fill=1, stroke=1)
    c.setFillColor(HexColor("#173B58"))
    c.setFont("Helvetica", 10)
    c.drawCentredString(x + w / 2, y + h / 2 - 3, label)


text(36, 598, "1. Request flow: POST /tasks", 14, True)
c.saveState()
c.translate(59.5, 30)
c.scale(0.8, 0.8)
shape(36, 635, 82, 38, "Request", "end")
shape(143, 630, 90, 48, "JSON type?", "decision")
shape(266, 630, 105, 48, "Valid note?", "decision")
shape(400, 635, 71, 38, "ID + save")
shape(499, 635, 60, 38, "201", "end")
arrow(118, 654, 143, 654)
arrow(233, 654, 266, 654)
text(241, 665, "Yes", 9)
arrow(371, 654, 400, 654)
text(376, 665, "Yes", 9)
arrow(471, 654, 499, 654)
shape(150, 565, 76, 34, "415", "end")
shape(280, 565, 76, 34, "400", "end")
arrow(188, 630, 188, 599)
text(196, 610, "No", 9)
arrow(318, 630, 318, 599)
text(326, 610, "No", 9)
c.restoreState()
text(36, 467, "Require a JSON object with a nonblank string note.", 10)

text(36, 433, "Diagram guide: draw.io", 8)
c.linkURL(
    "https://www.drawio.com/docs/getting-started/basic-flowchart/", (36, 431, 260, 441), relative=0
)
text(36, 410, "2. Validate, save, and retrieve (main.py)", 14, True)
text(36, 391, "A. Build GET /: return a greeting. Check it with test 1 on page 2.", 10)
text(36, 376, "B. Build POST /tasks: follow the graph. Trim the note; use a unique ID.", 10)
text(36, 361, "C. Build GET /tasks/<id>: return the task (200) or an error (404).", 10)
text(36, 346, "D. Save all tasks to JSON; load them at startup. Keep invalid files unchanged.", 10)
text(36, 324, "3. Explain HTTP status codes", 13, True)
text(36, 308, "Status codes describe the result of a request.", 10)
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle

body_style = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14)
rows = [
    ["Code", "Meaning", "Example in this assignment"],
    ["200 OK", "The request succeeded.", "You read a saved note or get the greeting."],
    ["201 Created", "A new resource was created.", "Your note was saved as a new task."],
    [
        "400 Bad Request",
        "The request contains invalid input.",
        "Invalid JSON or a missing/invalid note.",
    ],
    ["404 Not Found", "Resource not found.", "No task matches the ID you sent."],
    [
        "415 Unsupported\nMedia Type",
        "Unsupported content type.",
        "You sent a POST without a JSON content type.",
    ],
]
formatted = [rows[0]]
for row in rows[1:]:
    formatted.append(
        [
            Paragraph(
                ("<b>" + value.replace("\n", "<br/>") + "</b>")
                if index == 0
                else value.replace("\n", "<br/>"),
                body_style,
            )
            for index, value in enumerate(row)
        ]
    )
t = Table(formatted, colWidths=[130, 175, 218])
t.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), HexColor("#173B58")),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#EDF5FA"), HexColor("#FFFFFF")]),
            ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#CBD5DF")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]
    )
)
w, h = t.wrap(523, 300)
t.drawOn(c, 36, 298 - h)
highlight(62, "REMEMBER: 2xx = success. 4xx = a problem with the client request.")
text(36, 44, "Use curl -i to see the status code above the response body.", 10)
footer(1)
c.showPage()
c.setPageRotation(0)
text(36, 790, "4. Predict, run, compare", 25, True)
text(36, 765, "Before each test, predict the response. Run commands from the project root.", 10)


def cmd(y, label, line):
    text(36, y, label, 12, True)
    c.setFillColor(HexColor("#EDF5FA"))
    c.roundRect(36, y - 39, 523, 26, 5, fill=1, stroke=0)
    size = min(10, 503 / c.stringWidth(line, "Courier", 1))
    c.setFont("Courier", size)
    c.setFillColor(HexColor("#173B58"))
    c.drawString(46, y - 29, line)


cmd(720, "Terminal 1 — Start; leave running", "uv run python 01-backend-development/practice/01-basic-api/main.py")
text(36, 652, "Terminal 2 — Test the requests below", 12, True)
cmd(619, "1. Home → 200", "curl -i http://127.0.0.1:5000/")
cmd(
    544,
    "2. Save → 201; copy the returned id",
    "curl -i http://127.0.0.1:5000/tasks -H 'Content-Type: application/json' -d '{\"note\":\"Hello\"}'",
)
cmd(
    469,
    "3. Read → 200; replace YOUR_ID with your id",
    "curl -i http://127.0.0.1:5000/tasks/YOUR_ID",
)
cmd(394, "4. Missing task → 404", "curl -i http://127.0.0.1:5000/tasks/missing")
cmd(
    319,
    "5. Missing note → 400",
    "curl -i http://127.0.0.1:5000/tasks -H 'Content-Type: application/json' -d '{}'",
)
text(36, 246, "6. Restart → same note", 12, True)
text(36, 226, "Terminal 1: Ctrl+C, then start again. Terminal 2: repeat test 3.", 11)
text(36, 205, "Flags: -i shows status; -H sets a header; -d sends data using POST.", 9)
highlight(177, "DONE WHEN: Two saved notes survive restart, and you can explain the flow.")
text(36, 143, "5. Check your understanding", 14, True)
text(36, 120, "1. How does a note move from the HTTP request into tasks.json?", 10)
text(36, 100, "2. Why does creating a task return 201, while reading it returns 200?", 10)
text(36, 80, "3. What happens if you send an empty note? What if the ID is unknown?", 10)
text(36, 60, "4. Why can you read the same task after restarting the server?", 10)
text(36, 40, "5. If saving fails, why should the task not be added to memory?", 10)
footer(2)
c.save()
