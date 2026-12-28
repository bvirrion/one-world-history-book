#!/usr/bin/env python3
"""lone_solution.py <pdf>...: pages whose last line of text is a 'Solution of ...' heading (nothing under it)."""
import re, subprocess, sys
bad = 0
for pdf in sys.argv[1:]:
    pages = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.split("\f")
    for n, page in enumerate(pages, 1):
        lines = [l.strip() for l in page.split("\n") if l.strip()]
        while lines and re.fullmatch(r"[\divxlc ]+|.*one-course\.com.*", lines[-1]):
            lines.pop()
        if lines and ((re.match(r"Solution of (Exercise|Problem|Weekend)", lines[-1]) and lines[-1].endswith(").")) or re.match(r"Chapter \d+ — ", lines[-1])):
            bad += 1; print(f"{pdf} p. {n}: {lines[-1]}")
print(f"lone_solution: {bad} heading(s) alone at the foot of a page"); sys.exit(bool(bad))
