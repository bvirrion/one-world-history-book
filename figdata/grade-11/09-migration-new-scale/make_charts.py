"""Chapter 23 of Book 2: arrivals in four American countries; the share of arrivals who went away again."""
from cited import load_cited
from figout import write_table


def arrivals():
    d = load_cited(__file__, "arrivals")
    d["all"] = (d["total"].astype(float) / 1000).round(0).astype(int)
    d["usa"] = (d["total"].astype(float) * d["us"].astype(float) / 100000).round(0).astype(int)
    return d[["year", "all", "usa"]]


def returns():
    d = load_cited(__file__, "returns")
    d["rank"] = range(len(d), 0, -1)
    return d[["rank", "share"]]


if __name__ == "__main__":
    write_table(arrivals(), __file__, "arrivals")
    write_table(returns(), __file__, "returns")
