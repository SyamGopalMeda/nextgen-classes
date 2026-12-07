# Brief for deck-part agents (Day 1 · Python basics · CLEAR edition)

Read: ../OUTLINE.md (sections, minutes, what is NOT taught today) and
/Users/raju_261/Projects/Videos/presentations/BRIEF.md (slide types + field limits; JSON format; check tool).
IGNORE BRIEF.md's "v2 LANGUAGE STANDARD" tone (senior-engineer depth): the owner rejected that as unclear. This deck is for beginners.

## Clarity rules (stricter than BRIEF.md limits; these win)
- ONE idea per slide. Few words. A student should understand each slide in 5 seconds.
- Titles: ≤ 45 chars, plain English that states the point ("print() shows output on the screen").
- Every new idea: everyday example first (tiffin label, canteen token, exam hall ticket, WhatsApp, cricket score), then code.
- `code` slides: ≤ 8 lines, ≤ 40 chars/line, ALWAYS with `output`, real runnable Python 3. Optional `explain` (≤ 3 items, ≤ 60 chars each).
- `cards`: 2–4 cards, d ≤ 70 chars. `flow`: 3–5 steps, d ≤ 45 chars. `table`: ≤ 5 rows, cells ≤ 30 chars.
- `concept`: every field ≤ 120 chars, simple words (definition / analogy / technical = "how it works" / why = "why it matters to you").
- `explain`: lead ≤ 220 chars, 2–3 points with d ≤ 70 chars.
- `quiz`: simple predict-the-output or spot-the-bug, q ≤ 90 chars, options ≤ 30 chars, explain ≤ 80 chars.
- `mistake` (wrong vs right): great for beginners; use mono: true for code.
- `activity`: goal starts with "Notebook § N:", 3–5 short steps (≤ 70 chars), minutes = time students type.
- No `bullets` slides. No bytecode, id(), type hints, Decimal, venv, PEP numbers, if/loops/lists/functions.
- Speaker notes (every slide): 3–5 short sentences: what to say, what to type live, one question to ask the class.
- Use names Ravi, Priya, Arjun; CampusConnect; Tech Fest; marks out of 100; attendance.
- Emoji only in `icon` fields.

## Output
Write ONLY your part file: a JSON **list** of slide objects → /Users/raju_261/Projects/Videos/nextgen-day01/specs/parts/<X>.json
Validate: `cd /Users/raju_261/Projects/Videos/nextgen-day01/specs && /Users/raju_261/Projects/Videos/presentations/.venv/bin/python merge.py`
It merges whatever parts exist and runs check.py. Fix every problem that points at YOUR slide indexes (merge.py prints each part's index range).
Ignore whole-deck problems (slide count, total minutes, missing objectives/recap/quiz counts) while other parts are missing.
Then Read /Users/raju_261/Projects/Videos/nextgen-day01/previews/D01-python-basics.jpg and fix anything crowded or broken in your slides.
Do not edit any other file. Report: slide count, minutes, anything unsure.
