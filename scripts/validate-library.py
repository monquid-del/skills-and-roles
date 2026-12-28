#!/usr/bin/env python3
"""Basic structural validation for the Strategic Experience & Product Intelligence library."""
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = list((ROOT / "skills").glob("*/ */SKILL.md"))
# Glob above is intentionally supplemented by recursive discovery.
skills = list((ROOT / "skills").rglob("SKILL.md"))
for path in skills:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{path}: missing YAML frontmatter")
        continue
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{path}: malformed frontmatter")
        continue
    front = match.group(1)
    for field in ("name:", "description:", "category:", "type:", "version:", "status:"):
        if not re.search(rf"(?m)^{re.escape(field)}", front):
            errors.append(f"{path}: missing {field[:-1]}")
    if not re.search(r"(?m)^# ", text):
        errors.append(f"{path}: missing H1")
agents = list((ROOT / "agents").rglob("*.md"))
commands = list((ROOT / "commands").rglob("*.md"))
print(f"Skills: {len(skills)}")
print(f"Agent markdown files: {len(agents)}")
print(f"Command markdown files: {len(commands)}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Structural validation passed.")
