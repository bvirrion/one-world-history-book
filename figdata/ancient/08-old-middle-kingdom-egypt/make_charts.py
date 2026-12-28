"""Volumes of royal pyramids (after Lehner); flood heights read from the Palermo Stone (Breasted 1906, sections 93-159)."""
import pandas as pd
from cited import load_cited
from figout import write_table

# cubits, palms, fingers of every legible year; a span is counted as 3 palms
S = 3
HEIGHTS = [
    [(6, 0, 0), (4, 1, 0), (5, 5, 1), (5, 1, 0), (5, 0, 0), (6, 1, 0), (4, S, 0)],
    [(3, 1, 2), (4, S, 0), (8, 0, 3), (3, S, 0), (5, 2, 0), (5, 1, 2), (4, 2, 0), (2, 0, 0), (5, 0, 0), (4, S, 0), (6, 1, 2), (2, S, 0), (3, 5, 2)],
    [(3, 4, 2), (4, 0, 2), (4, 1, 2), (4, 4, 0), (3, 4, 2), (4, 0, 3), (4, 0, 3), (1, 0, 0), (3, 4, 3), (3, 5, 2), (2, 0, 2), (2, 0, 2), (3, 0, 0)],
    [(2, 4, 1.5), (2, 3, 1), (3.667, 0, 0), (1, 6, 2.5), (4, 2, 2.667), (4, 2, 0), (4, 2, 2.667), (4, 1.667, 0), (2, 3, 2.75), (3, 3, 2)],
    [(2, 0, 2), (5, 1, 1), (2, 2, 2.667), (4, 3, 2.5), (4, 0, 2.5), (2, 0, 2.25)],
]


def cubits(h):
    return h[0] + h[1] / 7 + h[2] / 28


def floods():
    rows, x = [], 0
    for g, group in enumerate(HEIGHTS, 1):
        for h in group:
            x += 1
            rows.append((x, g, round(cubits(h), 2)))
        x += 2
    return pd.DataFrame(rows, columns=["x", "group", "height"])


def means():
    f, d = floods(), load_cited(__file__, "floodmeans")
    d["start"] = [f[f.group == g].x.min() - 0.6 for g in range(1, 6)]
    d["end"] = [f[f.group == g].x.max() + 0.6 for g in range(1, 6)]
    return d[["reign", "mean", "years", "start", "end"]]


def meanlines():
    rows = []
    for m, a, b in means()[["mean", "start", "end"]].itertuples(index=False):
        rows += [(a, m), (b, m), (b + 0.1, "nan")]
    return pd.DataFrame(rows, columns=["x", "mean"])


def pyramids():
    d = load_cited(__file__, "pyramids")
    d["row"] = range(1, len(d) + 1)
    return d[["name", "volume", "row"]]


if __name__ == "__main__":
    write_table(floods(), __file__, "floods")
    write_table(means(), __file__, "floodmeans")
    write_table(meanlines(), __file__, "meanlines")
    write_table(pyramids(), __file__, "pyramids")
