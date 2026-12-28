"""Eratosthenes' circumference of 252,000 stades, in km, for three proposed lengths of the stade."""
from cited import load_cited
from figout import write_table

STADES = 252_000
MERIDIAN_KM = 40_008   # through the poles, WGS 84

if __name__ == "__main__":
    d = load_cited(__file__, "stades")
    d["metres"] = d.metres.astype(float)
    d["km"] = (STADES * d.metres / 1000).round(0).astype(int)
    d["pct"] = ((d.km / MERIDIAN_KM - 1) * 100).round(0).astype(int)
    assert list(d.pct) == [-1, 5, 17], list(d.pct)
    d.insert(0, "row", range(1, len(d) + 1))
    write_table(d[["row", "metres", "km", "pct"]], __file__, "stades")
