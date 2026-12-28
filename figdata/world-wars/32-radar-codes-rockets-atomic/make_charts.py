"""Chapter 32: cost of the Manhattan Project by site (Hewlett and Anderson, in Schwartz), V-2 arrivals on land in the United Kingdom by month (Collier, appendix XLIX)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "cost").drop(columns="ledger")
    assert abs(c["cost"].astype(float).sum() - 1889.6) < 0.5
    c["row"] = range(len(c), 0, -1)
    write_table(c[["row", "cost"]], __file__, "cost")
    v = load_cited(__file__, "v2").drop(columns="ledger")
    assert (v["london"].astype(int) + v["elsewhere"].astype(int) == v["total"].astype(int)).all()
    assert v["total"].astype(int).sum() == 1054 and v["london"].astype(int).sum() == 517
    write_table(v, __file__, "v2")
