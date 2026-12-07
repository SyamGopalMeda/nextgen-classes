# NextGen Career Accelerator 2026 · Python Day 1 of 3 (Week 01)
Full Python in 6 hours: see `PYTHON-3-DAY-PLAN.md`.
**Python basics: your first program**: Tech Drona theme · 2-hour live session · Google Colab · zero Python assumed

| File | What it is |
|---|---|
| `decks/TechDrona-NextGen-Day01-Python-Basics.pptx` | Class deck: 54 slides, 95 min, one idea per slide, click-by-click animations, speaker notes on every slide |
| `notebook/TechDrona-NextGen-Day01-Python-Basics.ipynb` | Colab notebook: same sections (§0–§8), ▶ Run this examples, 🧪 Your turn tasks, ✅ automatic checks, hidden solutions, 🔮 predict-the-output |
| `orientation/TechDrona-NextGen-Orientation.pptx` | Orientation deck (78 min), if orientation happens on Day 1 |
| `specs/` | Deck source (`parts/A,B,C.json`); rebuild with `presentations/.venv/bin/python specs/merge.py` |
| `old-v1/` | The first (rejected) version, kept for reference |

## Before class
1. Upload the notebook to Google Drive and open it once in Colab (check the banner, and that Solution/Check cells are collapsed).
2. Share it as **Viewer**; students do **File › Save a copy in Drive**.
3. Students need only a Google account and a browser.

## Run of show (2 hours)
| Time | Deck | Notebook |
|---|---|---|
| 0–5 | Welcome: what a program is, why Python, the 3 Python days | § 0: run the hidden **setup cell** first |
| 5–13 | §1 Google Colab | § 1 task (3 min) |
| 13–23 | §2 print() and comments | § 2 task (3 min) |
| 23–40 | §3 Variables and data types | § 3 task (5 min) |
| 40–50 | §4 input() and type conversion | § 4 task (3 min) |
| 50–62 | §5 Operators and f-strings | § 5 canteen task (optional / homework) |
| 62–80 | §6 Conditions: if, elif, else | § 6 task (5 min) |
| 80–92 | §7 Mini project: report card with grade | § 7 build + ✅ Check (7 min) |
| 92–95 | §8 Recap and homework | § 8 homework cells |
| 95–120 | Doubts + lab time | finish tasks |

## Teacher tips
- After **Runtime › Restart**, students must re-run the § 0 setup cell (it holds the checker).
- Keep the first line `# 🧪 TASK § N` in task cells: the § 2, § 6 and § 7 checks use it to find the student's cell.
- `input()` cells use `ask()` with sample answers (`INTERACTIVE = False`) so "Run all" never gets stuck; set `INTERACTIVE = True` to type real answers.
- Not today: loops, lists, dictionaries, functions. Next: **Day 2: loops and collections**.
