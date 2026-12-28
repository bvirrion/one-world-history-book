#!/usr/bin/env python3
"""Which chapters a selection names. 3 = Book 3; 3B = its third B; 3:27 = chapter 27 of the book.

    python3 tools/chapters.py 3B        # number, file, title, status (stub or lines)
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pick(sel):
    m = re.fullmatch(r"(\d)([ABC]?)(?::(\d+))?", sel)
    if not m:
        sys.exit("selection %r: write 3, 3B or 3:27" % sel)
    b, t, k = m.groups()
    out = []
    for r in csv.DictReader(open(ROOT / "sources/chapters.csv", encoding="utf8")):
        if r["book"] == b and (not t or r["third"] == t) and (not k or r["k"] == k):
            stem = "%02d-%s" % (int(r["nn"]), r["slug"])
            r["stem"] = stem
            r["path"] = ROOT / "parts" / r["folder"] / (stem + ".tex")
            r["sol"] = ROOT / "parts" / r["folder"] / "solutions" / (stem + ".tex")
            r["fig"] = ROOT / "figdata" / r["folder"] / stem
            out.append(r)
    if not out:
        sys.exit("selection %r names no chapter" % sel)
    return out


if __name__ == "__main__":
    for r in pick(sys.argv[1]):
        src = r["path"].read_text(encoding="utf8")
        state = "stub" if "% STUB" in src else "%d lines" % (src.count("\n"))
        print("%3s %s %s | %s | %s" % (r["k"], r["third"], r["path"].relative_to(ROOT), r["title"], state))
