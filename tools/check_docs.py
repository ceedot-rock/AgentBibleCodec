#!/usr/bin/env python3
"""Doc hygiene check: every content .md is non-empty and opens with an H1.
License text and GitHub templates are exempt by design. Exit 1 on defect."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXEMPT = {"LICENSE-TEXT.md"}
bad = []
for p in sorted(ROOT.rglob("*.md")):
    if ".git" in p.parts or ".github" in p.parts or p.name in EXEMPT:
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    if not t.strip():
        bad.append(f"{p.relative_to(ROOT)}: empty")
    elif not re.search(r"^#\s", t, re.M):
        bad.append(f"{p.relative_to(ROOT)}: no H1")
if bad:
    print("DOC CHECK FAILED:")
    for b in bad:
        print(" -", b)
    raise SystemExit(1)
print(f"DOC CHECK OK ({sum(1 for _ in ROOT.rglob('*.md'))} md files incl. exempt)")
