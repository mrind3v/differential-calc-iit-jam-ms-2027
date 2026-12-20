#!/usr/bin/env python3
"""Deterministically parse Differential_Calculus_JAM_MS_2027_Problem_Set.md into
src/data/units/differential-calculus.json with zero alteration to math content.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_MD = ROOT.parent / "Differential_Calculus_JAM_MS_2027_Problem_Set.md"
OUT_JSON = ROOT / "src" / "data" / "units" / "differential-calculus.json"

text = SRC_MD.read_text(encoding="utf-8")

# ---------------------------------------------------------------------------
# 1. Extract notation conventions from the header
# ---------------------------------------------------------------------------
notation_notes = [
    r"$\log x$ denotes the natural logarithm $\ln x$ (Notes Pt 10).",
    r"$\lfloor x \rfloor$ is the greatest integer $\le x$, $\{x\} = x - \lfloor x \rfloor$ is the fractional part, and $\operatorname{sgn}(x)$ is the sign function (Notes Pt 17).",
    r"Mixed partials follow Notes Pt 52: $f_{xy} = \frac{\partial}{\partial x}\!\left(\frac{\partial f}{\partial y}\right)$ and $f_{yx} = \frac{\partial}{\partial y}\!\left(\frac{\partial f}{\partial x}\right)$.",
    r"Hessian notation at a critical point $(a,b)$ follows Notes Pt 57: $r = f_{xx}$, $s = f_{xy}$, $t = f_{yy}$, $\det H = rt - s^2$.",
    r"Gradient & Lagrange multiplier notation follow Notes Pt 61: $\nabla f = \lambda \nabla g$.",
    r"Polar test for 2D limits follows Notes Pt 48: $f(x,y) = r^n K(\theta)$.",
]

# ---------------------------------------------------------------------------
# 2. Parse Step 1.2 Master 26-Pattern Table
# ---------------------------------------------------------------------------
s12_start = text.index("## 1.2 Master 26-Pattern Archetype")
s13_start = text.index("## 1.3 Under-Represented")
table_text = text[s12_start:s13_start]

def split_md_row(line: str) -> list[str]:
    """Split a Markdown table row on '|' outside of inline $...$ math spans."""
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    cells = []
    cur = []
    in_math = False
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch == "$" and (i == 0 or inner[i - 1] != "\\"):
            in_math = not in_math
            cur.append(ch)
        elif ch == "|" and not in_math:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


patterns = []
for line in table_text.splitlines():
    if not line.strip().startswith("| **DC-"):
        continue
    cells = split_md_row(line)
    assert len(cells) == 8, f"Expected 8 columns in pattern row, got {len(cells)}: {line}"
    pid = re.sub(r"\*\*", "", cells[0]).strip()
    title = cells[1].strip()
    pyq_refs = cells[2].strip()
    status_raw = cells[3].strip()
    notes_cell = cells[4].strip()
    spot_it_fast = cells[5].strip()
    primary_traps = cells[6].strip()

    under_rep = "UNDER-REPRESENTED" in status_raw.upper()
    syllabus_status = re.sub(r"\*\*", "", status_raw).strip()

    # Split notes cell on " — " if present
    if " — " in notes_cell:
        notes_refs, notes_shortcut = notes_cell.split(" — ", 1)
    else:
        notes_refs, notes_shortcut = notes_cell, ""

    patterns.append({
        "id": pid,
        "title": title,
        "pyqRefs": pyq_refs,
        "syllabusStatus": syllabus_status,
        "underRepresented": under_rep,
        "notesRefs": notes_refs.strip(),
        "notesShortcut": notes_shortcut.strip(),
        "spotItFast": spot_it_fast,
        "primaryTraps": primary_traps,
    })

assert len(patterns) == 26, f"Expected 26 patterns, got {len(patterns)}"
pattern_ids = {p["id"] for p in patterns}

# ---------------------------------------------------------------------------
# 3. Parse Step 3A Compact Master Answer Key
# ---------------------------------------------------------------------------
s3a_start = text.index("## 3A. Compact Master Answer Key")
s3b_start = text.index("## 3B. Fast Exam-Hall Micro-Solutions")
ak_text = text[s3a_start:s3b_start]

ak_map = {}
ak_row_pat = re.compile(
    r"^\|\s*Q(\d+)\s*\|\s*(DC-\d{2})\s*\|\s*(MCQ|MSQ|NAT)\s*\|\s*(Core|Exam-Standard|Trap-Heavy)\s*\|\s*\*\*([^*]+)\*\*(?:\s*\(([^)]+)\))?\s*\|$",
    re.M,
)
for m in ak_row_pat.finditer(ak_text):
    num = int(m.group(1))
    pid = m.group(2)
    fmt = m.group(3)
    diff = m.group(4)
    ans_raw = m.group(5).strip()
    extra = (m.group(6) or "").strip()
    ak_map[num] = (pid, fmt, diff, ans_raw, extra)

assert len(ak_map) == 108, f"Expected 108 Answer Key rows, got {len(ak_map)}"

# ---------------------------------------------------------------------------
# 4. Parse Step 3B Fast Exam-Hall Micro-Solutions
# ---------------------------------------------------------------------------
s3b_text = text[s3b_start:]
sol_blocks = re.split(r"(?=^### Q\d+ — )", s3b_text, flags=re.M)
sol_map = {}
for block in sol_blocks:
    if not block.startswith("### Q"):
        continue
    lines = block.strip().splitlines()
    m_head = re.match(r"^### Q(\d+) — \*\*([^*]+)\*\*", lines[0])
    assert m_head, f"Bad solution header: {lines[0]}"
    num = int(m_head.group(1))
    body_lines = lines[1:]

    sol_lines = []
    common_mistake = ""
    for line in body_lines:
        if line.strip().startswith("- **Common Mistake:**"):
            common_mistake = line.strip()[len("- **Common Mistake:**"):].strip()
        else:
            sol_lines.append(line)

    solution = "\n".join(sol_lines).strip()
    assert solution, f"Empty solution for Q{num}"
    assert common_mistake, f"Empty commonMistake for Q{num}"
    sol_map[num] = (solution, common_mistake)

assert len(sol_map) == 108, f"Expected 108 solutions, got {len(sol_map)}"

# ---------------------------------------------------------------------------
# 5. Parse Step 2 Questions (Q1..Q108)
# ---------------------------------------------------------------------------
s2_start = text.index("# Step 2 — Comprehensive Practice Problem Set")
s3_start = text.index("# Step 3 — Answer Key & Fast Exam-Hall Micro-Solutions")
s2_text = text[s2_start:s3_start]

q_splits = re.split(r"(?=^### Q\d+ \[PYQ-Style\])", s2_text, flags=re.M)
q_head_pat = re.compile(
    r"^### Q(\d+) \[PYQ-Style\] \[(DC-\d{2})\] \[Format: (MCQ|MSQ|NAT)\] "
    r"\[Difficulty: (Core|Exam-Standard|Trap-Heavy)\] \[Target Time: ([0-9.]+) min\](?: \[(Hybrid/Twist)\])?$"
)
opt_pat = re.compile(r"^- \(([A-D])\)\s+(.*)$")

problems = []
for chunk in q_splits:
    if not chunk.startswith("### Q"):
        continue
    # Strip trailing module headers or horizontal rules
    lines = chunk.rstrip().splitlines()
    while lines and (lines[-1].strip() == "" or lines[-1].strip() == "---" or lines[-1].startswith("## Module")):
        lines.pop()

    header = lines[0].strip()
    mh = q_head_pat.match(header)
    assert mh, f"Bad question header: {header}"
    num = int(mh.group(1))
    pid = mh.group(2)
    fmt = mh.group(3)
    diff = mh.group(4)
    target_time = float(mh.group(5))
    is_hybrid = mh.group(6) == "Hybrid/Twist"

    assert pid in pattern_ids, f"Unknown pattern {pid} in Q{num}"
    ak_pid, ak_fmt, ak_diff, ans_raw, extra = ak_map[num]
    assert (pid, fmt, diff) == (ak_pid, ak_fmt, ak_diff), f"Metadata mismatch Q{num}"

    body_lines = lines[1:]
    stmt_lines = []
    options = []
    for line in body_lines:
        mo = opt_pat.match(line)
        if mo:
            options.append({"key": mo.group(1), "text": mo.group(2).strip()})
        else:
            # Skip any trailing horizontal rule inside chunk
            if line.strip() == "---":
                continue
            stmt_lines.append(line)

    statement = "\n".join(stmt_lines).strip()
    assert statement, f"Empty statement for Q{num}"

    if fmt in ("MCQ", "MSQ"):
        assert len(options) == 4, f"Q{num} ({fmt}) expected 4 options, got {len(options)}"
    else:
        assert len(options) == 0, f"Q{num} (NAT) should have 0 options, got {len(options)}"

    # Build typed answer object
    if fmt == "MCQ":
        assert ans_raw in ("A", "B", "C", "D"), f"Bad MCQ answer {ans_raw} for Q{num}"
        answer = {"type": "MCQ", "correct": ans_raw}
    elif fmt == "MSQ":
        correct = [o.strip() for o in ans_raw.split(",")]
        assert all(o in ("A", "B", "C", "D") for o in correct) and len(correct) >= 1
        answer = {"type": "MSQ", "correct": correct}
    else:
        exact = float(ans_raw)
        tol_m = re.search(r"([+-]?\d+(?:\.\d+)?)\s+to\s+([+-]?\d+(?:\.\d+)?)", extra)
        if tol_m:
            vmin = float(tol_m.group(1))
            vmax = float(tol_m.group(2))
            rounding_note = "round off to 2 decimal places"
        else:
            vmin = exact
            vmax = exact
            rounding_note = "exact integer" if exact.is_integer() and "." not in ans_raw else "exact decimal"
        assert vmin <= exact <= vmax, f"NAT tolerance mismatch Q{num}: {vmin} <= {exact} <= {vmax}"
        answer = {
            "type": "NAT",
            "display": ans_raw,
            "exact": exact,
            "min": vmin,
            "max": vmax,
            "roundingNote": rounding_note,
        }

    # Assign realistic JAM MS marks: Core MCQ/NAT = 1 mark, Exam-Standard/Trap-Heavy MCQ/NAT & all MSQ = 2 marks
    marks = 1 if (diff == "Core" and fmt in ("MCQ", "NAT")) else 2
    negative_marks = round(marks / 3, 6) if fmt == "MCQ" else 0

    solution, common_mistake = sol_map[num]

    problems.append({
        "id": f"DC-Q{num}",
        "number": num,
        "unitId": "differential-calculus",
        "patternId": pid,
        "format": fmt,
        "difficulty": diff,
        "targetTimeMin": target_time,
        "isHybridTwist": is_hybrid,
        "marks": marks,
        "negativeMarks": negative_marks,
        "statement": statement,
        "options": options,
        "answer": answer,
        "solution": solution,
        "commonMistake": common_mistake,
    })

assert len(problems) == 108, f"Expected 108 problems, got {len(problems)}"
assert [p["number"] for p in problems] == list(range(1, 109)), "Non-contiguous question numbers"

fmt_counts = {f: sum(1 for p in problems if p["format"] == f) for f in ("MCQ", "MSQ", "NAT")}
assert fmt_counts == {"MCQ": 46, "MSQ": 28, "NAT": 34}, f"Unexpected format counts: {fmt_counts}"

dataset = {
    "id": "differential-calculus",
    "code": "DC",
    "title": "Differential Calculus",
    "exam": "IIT JAM MS 2027",
    "section": "Section 2 — Differential Calculus of One and Two Real Variables",
    "description": "108 newly authored [PYQ-Style] problems synthesizing the JAM 2027 MS syllabus, Short Notes v2 (Points 1–61), and 2005–2025 PYQs across 26 patterns.",
    "sourceNote": "98 in-scope PYQs mapped (15 removed ODEs and 3 pure Integral Calculus items separated). PDF Erratum noted on Q114 (mathematically B, printed A).",
    "notationNotes": notation_notes,
    "patterns": patterns,
    "problems": problems,
}

OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
OUT_JSON.write_text(json.dumps(dataset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(f"SUCCESS: Wrote {OUT_JSON}")
print(f"  Patterns: {len(patterns)} (under-represented: {sum(1 for p in patterns if p['underRepresented'])})")
print(f"  Problems: {len(problems)} | Formats: {fmt_counts}")
print(f"  Hybrid/Twist: {sum(1 for p in problems if p['isHybridTwist'])}")
