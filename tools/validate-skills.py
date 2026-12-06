#!/usr/bin/env python3
"""validate-skills.py — validate every SKILL.md in skills/.

Checks: frontmatter exists, has name + description, name matches
folder name, file is non-empty. Exit 1 on any failure.

Usage: python3 tools/validate-skills.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
failures = 0

for skill_dir in sorted((ROOT / "skills").iterdir()):
    if not skill_dir.is_dir():
        continue
    skill_file = skill_dir / "SKILL.md"
    label = skill_dir.name
    if not skill_file.exists():
        print(f"[FAIL] {label}: SKILL.md missing")
        failures += 1
        continue
    text = skill_file.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    if not m:
        print(f"[FAIL] {label}: frontmatter missing or malformed")
        failures += 1
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, flags=re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, flags=re.M)
    if not name or name.group(1).strip() != label:
        print(f"[FAIL] {label}: frontmatter name must match folder name")
        failures += 1
        continue
    if not desc or len(desc.group(1).strip()) < 20:
        print(f"[FAIL] {label}: description too short (must say when to use it)")
        failures += 1
        continue
    if len(text) < 500:
        print(f"[WARN] {label}: SKILL.md is short ({len(text)} chars) — consider more detail")
    print(f"[PASS] {label}: name + description OK ({len(text)} chars)")

print(f"\n{'FAIL' if failures else 'PASS'}: {failures} failure(s)")
sys.exit(1 if failures else 0)
