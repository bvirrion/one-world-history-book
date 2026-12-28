#!/usr/bin/env python3
"""Errors, undefined references and overfull boxes of one build log.

    python3 tools/log_check.py build/3B/one_world_history_book_3_B.log 3

A reference is "elsewhere" when its label exists in the book's sources (a third or a chapter does not contain the
whole book); any other undefined reference is "missing". For a whole-book log every undefined reference is an error.
Exit 1 unless errors, missing references and overfull boxes are all 0.
"""
import csv
import re
import sys
from pathlib import Path

log, n = Path(sys.argv[1]), sys.argv[2]
if not log.exists():
    sys.exit("no log: %s" % log)
raw = log.read_text(encoding="latin-1")
flat = re.sub(r"(?<=.{79})\n", "", raw)          # TeX wraps its log at 79 characters
errors = re.findall(r"^! .*(?:\n.*){0,3}", raw, re.M)
und = set(re.findall(r"Reference `([^']+)' on page", flat)) | set(re.findall(r"Hyper reference `([^']+)' on page", flat))
other = [x for x in re.findall(r"^.*undefined.*$", flat, re.M | re.I)
         if "eference" not in x and "There were undefined" not in x]
over = re.findall(r"^Overfull .*(?:\n.*){0,2}", raw, re.M)
whole = log.parent.name == "build"
labels = set()
if not whole:
    for f in {r["folder"] for r in csv.DictReader(open("sources/chapters.csv", encoding="utf8")) if r["book"] == n}:
        for p in Path("parts", f).rglob("*.tex"):
            src = re.sub(r"(?<!\\)%.*", "", p.read_text(encoding="utf8"))
            labels |= set(re.findall(r"\\label\{([^}]+)\}", src))
            labels |= {"sol:" + x for x in re.findall(r"\\begin\{solution\}\{([^}]+)\}", src)}
missing = sorted(x for x in und if x not in labels)
pages = re.findall(r"\((\d+) pages?", raw)
print("  errors %d, undefined missing %d%s, overfull %d; %s pages" % (
    len(errors), len(missing) + len(other), "" if whole else " (elsewhere %d)" % (len(und) - len(missing)),
    len(over), pages[-1] if pages else "?"))
for x in errors[:5]:
    print("   ", x.replace("\n", "\n    "))
for x in missing[:20]:
    print("    missing label:", x)
for x in other[:5]:
    print("   ", x)
for x in over[:10]:
    print("   ", " | ".join(x.split("\n")))
sys.exit(1 if errors or missing or other or over else 0)
