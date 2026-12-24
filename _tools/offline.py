#!/usr/bin/env python3
"""Check that sw.js lists every file the app needs with no internet, and no file that is gone.

    python -I _tools/offline.py

The app's files are: index.html (listed as './'), manifest.json, data/*.js, and everything in
assets/, icons/ and vendor/ except the LICENSE files. Prints `pass`, or each file that is wrong.
Rerun after adding, renaming or removing a file in those folders. Standard library only.
"""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
block = re.search(r"const FILES = \[(.*?)\];", (root / "sw.js").read_text(encoding="utf-8"), re.S)
if not block:
    sys.exit("fail: sw.js has no `const FILES = [...]` list")
listed = set(re.findall(r"'([^']+)'", block.group(1)))

needed = {"./", "manifest.json"} | {f.relative_to(root).as_posix() for f in root.glob("data/*.js")}
for folder in ("assets", "icons", "vendor"):
    needed |= {f.relative_to(root).as_posix() for f in (root / folder).rglob("*") if f.is_file() and f.name != "LICENSE"}

problems = [f"not in sw.js: {f}" for f in sorted(needed - listed)] + [f"in sw.js but not in the folders: {f}" for f in sorted(listed - needed)]
print("\n".join(problems) or f"pass: {len(listed)} files")
sys.exit(1 if problems else 0)
