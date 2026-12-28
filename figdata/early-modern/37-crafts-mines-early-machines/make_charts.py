"""Charcoal pig iron made in Britain and in the Weald, five-year means 1660-64 to 1795-99 (Riden 1994, table 3)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "charcoal")
    d["mid"] = d["years"].str[:4].astype(int) + 2
    for name in ("britain", "weald"):
        t = d[d.series == name]
        assert len(t) == 28 and t["mid"].is_monotonic_increasing
        write_table(t[["mid", "output"]], __file__, name)
