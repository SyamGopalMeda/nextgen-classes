"""Merge parts/A.json, B.json, C.json (each a JSON list of slides) into D01-python-basics.json and run check.py."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).parent
slides = []
for p in ("A", "B", "C"):
    f = H / "parts" / f"{p}.json"
    if f.exists():
        part = json.loads(f.read_text())
        print(f"part {p}: slides {len(slides)}..{len(slides) + len(part) - 1}, {sum(float(s.get('min', 0)) for s in part)} min")
        slides += part
spec = {"label": "NextGen · Week 01 · Day 1 · Python basics", "file": "TechDrona-NextGen-Day01-Python-Basics",
        "title": "Python basics: your first program", "slides": slides}
out = H / "D01-python-basics.json"
out.write_text(json.dumps(spec, indent=1, ensure_ascii=False))
V = "/Users/raju_261/Projects/Videos/presentations"
sys.exit(subprocess.run([f"{V}/.venv/bin/python", f"{V}/check.py", str(out)]).returncode)
