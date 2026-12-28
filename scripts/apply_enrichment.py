#!/usr/bin/env python3
"""Merge expanded multiline solutions, alternative approaches, common mistakes,
and pattern audit guides into src/data/units/differential-calculus.json while
verifying ZERO modification to any problem statement, option, or answer.
"""
import hashlib
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "src" / "data" / "units" / "differential-calculus.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enrichment.patterns import PATTERNS  # noqa: E402

Q_MODULES = [
    "enrichment.q01_q28",
    "enrichment.q29_q58",
    "enrichment.q59_q83",
    "enrichment.q84_q108",
]

q_data = {}
for mod_name in Q_MODULES:
    mod = importlib.import_module(mod_name)
    overlap = set(q_data).intersection(mod.PROBLEMS)
    assert not overlap, f"Duplicate keys across modules: {sorted(overlap)}"
    q_data.update(mod.PROBLEMS)

dataset = json.loads(DATA_PATH.read_text(encoding="utf-8"))

# Snapshot immutable math fields to guarantee ZERO alteration
def math_fingerprint(problems):
    core = [
        {
            "id": p["id"],
            "number": p["number"],
            "patternId": p["patternId"],
            "format": p["format"],
            "difficulty": p["difficulty"],
            "statement": p["statement"],
            "options": p["options"],
            "answer": p["answer"],
        }
        for p in problems
    ]
    return hashlib.sha256(json.dumps(core, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()

before_hash = math_fingerprint(dataset["problems"])

# Verify and merge all active patterns
assert len(dataset["patterns"]) > 0
for pat in dataset["patterns"]:
    pid = pat["id"]
    assert pid in PATTERNS, f"Missing pattern enrichment for {pid}"
    en = PATTERNS[pid]
    for field in ("spotItFast", "notesShortcut", "primaryTraps"):
        val = en[field].strip()
        assert "\n" in val, f"Pattern {pid}.{field} must be multiline"
        pat[field] = val

# Verify and merge all active problems (keyed by original Q number from stable id)
assert len(dataset["problems"]) > 0
for prob in dataset["problems"]:
    orig_num = int(prob["id"].removeprefix("DC-Q"))
    assert orig_num in q_data, f"Missing enrichment for {prob['id']} (Q{prob['number']})"
    en = q_data[orig_num]
    fast = en["fast"].strip()
    std = en["standard"].strip()
    alt = [a.strip() for a in en["alt"]]
    mistake = en["mistake"].strip()

    assert len(fast.splitlines()) >= 3, f"{prob['id']} fast solution needs >= 3 lines"
    assert len(std.splitlines()) >= 4, f"{prob['id']} standard solution needs >= 4 lines"
    assert 1 <= len(alt) <= 3 and all(alt), f"{prob['id']} needs 1-3 alternative approaches"
    assert len(mistake.splitlines()) >= 2, f"{prob['id']} commonMistake needs >= 2 lines"

    prob["fastSolution"] = fast
    prob["solution"] = fast  # backward-compatible fallback
    prob["standardSolution"] = std
    prob["alternativeApproaches"] = alt
    prob["commonMistake"] = mistake

after_hash = math_fingerprint(dataset["problems"])
assert before_hash == after_hash, "CRITICAL: Immutable math fields changed!"

DATA_PATH.write_text(json.dumps(dataset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"SUCCESS: Enriched {len(dataset['patterns'])} patterns and {len(dataset['problems'])} problems in {DATA_PATH}")
print(f"  Math SHA-256 invariance check PASSED: {after_hash[:16]}...")
print(f"  Total alternative approaches added: {sum(len(p['alternativeApproaches']) for p in dataset['problems'])}")
