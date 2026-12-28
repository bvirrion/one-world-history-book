"""Aryabhata's table of half-chord differences against exact values, and the radiocarbon dates of the Bakhshali leaves."""
import math

from cited import load_cited
from figout import write_table

RADIUS = 3438


def sines():
    d = load_cited(__file__, "sines")
    d["k"] = range(1, len(d) + 1)
    d["step"] = d["step"].astype(int)
    d["angle"] = d["k"] * 3.75
    d["total"] = d["step"].cumsum()
    exact = [RADIUS * math.sin(math.radians(a)) for a in d["angle"]]
    d["exact"] = [round(x, 2) for x in exact]
    d["exactstep"] = [round(b - a, 2) for a, b in zip([0.0] + exact[:-1], exact)]
    d["error"] = [round(t - x, 2) for t, x in zip(d["total"], exact)]
    return d[["k", "angle", "step", "exactstep", "total", "exact", "error"]]


def bakhshali():
    d = load_cited(__file__, "bakhshali")
    for c in ("start", "end"):
        d[c] = d[c].astype(int)
    d["y"] = range(len(d), 0, -1)
    d["mid"] = (d["start"] + d["end"]) / 2
    d["half"] = (d["end"] - d["start"]) / 2
    return d[["leaf", "round", "y", "mid", "half", "start", "end"]]


if __name__ == "__main__":
    write_table(sines(), __file__, "sines")
    b = bakhshali()
    write_table(b[b["round"].astype(int) == 2017], __file__, "bak2017")
    write_table(b[b["round"].astype(int) == 2018], __file__, "bak2018")
