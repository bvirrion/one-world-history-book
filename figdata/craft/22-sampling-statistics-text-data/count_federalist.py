"""How src/federalist.csv was made:  python3 count_federalist.py <text of The Federalist, Project Gutenberg no. 1404>
The book itself is not kept here; only the counts are."""
import csv
import re
import sys
from pathlib import Path

from words import words

DISPUTED = set(range(49, 59)) | {62, 63}
MARKERS = ["upon", "while", "whilst", "enough"]


def main(path):
    t = Path(path).read_text(encoding="utf8")
    t = t[t.index("*** START"):t.index("*** END")]
    parts = re.split(r"\n\s*(?:THE )?FEDERALIST\.? No\. (\d+)", t)
    rows = []
    for no, body in zip(parts[1::2], parts[2::2]):
        by = re.search(r"\n\s*(HAMILTON|MADISON, with HAMILTON|MADISON|JAY)\s*\n", body)
        w = words(re.sub(r"\bPUBLIUS\b", " ", body[by.end():]))
        who = "disputed" if int(no) in DISPUTED else by.group(1).lower().replace("madison, with hamilton", "joint")
        rows.append([no, who, len(w)] + [w.count(m) for m in MARKERS])
    out = Path(__file__).resolve().parent / "src" / "federalist.csv"
    with out.open("w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([["paper", "author", "words"] + MARKERS] + rows)


if __name__ == "__main__":
    main(sys.argv[1])
