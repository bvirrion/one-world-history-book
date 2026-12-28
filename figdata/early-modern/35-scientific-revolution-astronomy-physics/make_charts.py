"""Kepler's third law on his own distances (as Newton prints them) and periods from a table of 1911: ln d and ln T lie on a line of slope 3/2."""
import math

from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "planets")
    for r in d.itertuples():
        assert abs(r.period**2 / r.dist**3 - 1) < 0.02, r.planet
    write_table(d[["planet", "dist", "period"]], __file__, "planets")
    line = d.iloc[[0, 5]].copy()
    line["dist"] = [0.3, 12.0]
    line["period"] = [math.pow(x, 1.5) for x in line["dist"]]
    write_table(line[["dist", "period"]], __file__, "law")
