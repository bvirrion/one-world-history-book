#!/usr/bin/env python3
"""Paragraphs of the text that print a date, a number or a quotation and have no ledger comment.

    python3 tools/unsourced.py 7:29 [7:30 ...]     # or a whole book: 7
    python3 tools/unsourced.py --count 7

A ledger comment covers its own paragraph, or, when a paragraph opens with it, the one just before too. Left out: exercises, solutions and the questions
of a set (they reuse the text), definitions, recall boxes, map labels, timelines and captions, source boxes. It finds what has no
row at all; it cannot tell whether the row covers every statement of the paragraph: that is the writer's and the reader's work.
"""
import csv
import re
import sys
from pathlib import Path

SKIP = ("exercise", "solution", "definition", "recall", "ommap", "omchart", "omfigure", "tikzpicture", "axis", "timebars", "tabular",
        "chronology", "beforeafter", "enumerate", "omtime", "source")
FACT = re.compile(r"\\num\{|\\est\{|\\bc|\\ad\{|\b\d[\d,.~]*\b|``")


def blocks(src):
    depth, cur, start = [], [], 0
    for n, ln in enumerate(src.split("\n"), 1):
        body = re.sub(r"(?<!\\)%.*", "", ln)
        for m in re.finditer(r"\\(begin|end)\{(\w+)\*?\}", body):
            if m[1] == "begin":
                depth.append(m[2])
            elif m[2] in depth:
                while depth.pop() != m[2]:
                    pass
        if any(d in SKIP for d in depth) or re.search(r"\\end\{(%s)" % "|".join(SKIP), body):
            continue
        if not ln.strip():
            if cur:
                yield start, "\n".join(cur)
            cur = []
            continue
        if not cur:
            start = n
        cur.append(ln)
    if cur:
        yield start, "\n".join(cur)


def bare(path):
    src = path.read_text(encoding="utf8").split("\\section{Exercises}")[0].split("\\begin{exercise}")[0]
    out = []
    for start, b in blocks(src):
        led = "% ledger:" in b
        text = re.sub(r"(?<!\\)%.*", "", b)
        text = re.sub(r"\\(label|cref|Cref|ref|index|omphoto|omrecon|input|includegraphics|chaptermark)(\[[^]]*\])?\{[^}]*\}", " ", text)
        words = len(re.findall(r"[A-Za-z]{2,}", text))
        if b.startswith("% ledger:") and out and out[-1][3]:      # written after the paragraph it covers
            out.pop()
        if not text.strip():
            continue
        if out:
            out[-1][3] = False
        if words > 14 and not text.lstrip().startswith("{") and FACT.search(text) and not led:
            out.append([start, words, " ".join(text.split())[:150], True])
    return out


def main():
    args = sys.argv[1:]
    count = "--count" in args
    args = [a for a in args if a != "--count"]
    if not args:
        sys.exit(__doc__)
    total = 0
    for a in args:
        b, _, c = a.partition(":")
        for r in csv.DictReader(open("sources/chapters.csv", encoding="utf8")):
            if r["book"] != b or (c and int(r["nn"]) != int(c)):
                continue
            for p in sorted(Path("parts", r["folder"]).glob("%02d-*.tex" % int(r["nn"]))):
                if "% STUB" in p.read_text(encoding="utf8"):
                    continue
                x = bare(p)
                total += len(x)
                print("%s: %d" % (p, len(x)))
                if not count:
                    for s, w, t, _ in x:
                        print("   line %d (%d words): %s" % (s, w, t))
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
