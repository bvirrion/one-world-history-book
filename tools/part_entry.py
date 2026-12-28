#!/usr/bin/env python3
"""The temporary entry file of one third or one chapter of a book (used by tools/build_part.sh).

    python3 tools/part_entry.py 3 B "" one_world_history_book_3_ancient.tex
    python3 tools/part_entry.py 3 "" 27 one_world_history_book_3_ancient.tex
"""
import csv
import sys

n, third, k, entry = sys.argv[1:5]
rows = [r for r in csv.DictReader(open("sources/chapters.csv", encoding="utf8")) if r["book"] == n]
if k:
    rows = [r for r in rows if r["k"] == k]
elif third:
    rows = [r for r in rows if r["third"] == third]
if not rows:
    sys.exit("no chapter matches %s %s %s" % (n, third, k))
body, sols, last, lastf = [], [], None, None
for r in rows:
    stem = "%02d-%s" % (int(r["nn"]), r["slug"])
    if (r["folder"], r["part"]) != last:
        last = (r["folder"], r["part"])
        key = "part." + r["folder"].replace("-", "") if int(n) <= 2 else "part.%s.%s" % (r["prefix"], r["part"])
        body.append("\\setcounter{part}{%d}\\part{\\omstr{%s}}" % (int(r["part"]) - 1, key))
    body.append("\\setcounter{chapter}{%d}\\ominput{%s}{%s}" % (int(r["k"]) - 1, r["folder"], stem))
    if r["folder"] != lastf:
        lastf = r["folder"]
        sols.append("\\chapter{\\omstr{part.sol.%s}}" % lastf)
    sols.append("\\ominputsol{%s}{%s}" % (r["folder"], stem))
print("\\newcommand{\\ompartsbody}{%\n" + "\n".join(body) + "}")
print("\\newcommand{\\omsolutionsbody}{%\n" + "\n".join(sols) + "}")
print("\\input{%s}" % entry)
