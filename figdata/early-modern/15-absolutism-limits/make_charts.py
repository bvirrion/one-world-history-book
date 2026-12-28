"""Money received by the French treasury and money spent in four years (Lavisse and others, Histoire de France, VIII-1, 1908)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "budget")
    assert (d["spent"] > d["received"]).all() and list(d["year"]) == [1683, 1697, 1706, 1715]
    d["pos"] = range(1, 5)
    write_table(d[["pos", "year", "received", "spent"]], __file__, "budget")
