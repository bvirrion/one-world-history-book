"""Weekly deaths in London (Ministry of Health 1920), deaths by province of British India (census of 1921), estimates of world deaths."""
from cited import load_cited
from figout import write_table


def london():
    """x counts weeks from the first week of 1918; 1918 had 52 registration weeks."""
    d = load_cited(__file__, "london").drop(columns="ledger")
    d["x"] = [int(w[1:]) + (52 if w[0] == "b" else 0) for w in d.week]
    d["deaths"] = d.deaths.astype(int)
    return d[["x", "deaths"]]


def india():
    d = load_cited(__file__, "india").drop(columns="ledger")
    d["rate"] = d.rate.astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "rate"]]


def world():
    d = load_cited(__file__, "world").drop(columns=["ledger", "estimate"]).astype(float)
    d["pos"] = range(len(d), 0, -1)
    d["mid"] = (d.low + d.high) / 2
    d["half"] = ((d.high - d.low) / 2).round(2)
    return d[["pos", "low", "high", "mid", "half"]].round(2)


if __name__ == "__main__":
    write_table(london(), __file__, "london")
    write_table(india(), __file__, "india")
    write_table(world(), __file__, "world")
