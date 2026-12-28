"""Nitrogen in Germany (US report of 1922), aircraft and engines built (Jones 1937), deaths per 100 men treated (US 1926, Mitchell and Smith 1931)."""
from cited import load_cited
from figout import write_table

SHORT_TON = 0.90718474  # tonnes in an American "net" ton of 2,000 pounds


def nitrogen():
    """Thousand tonnes of nitrogen a year."""
    d = load_cited(__file__, "nitrogen").drop(columns="ledger")
    for c in ("byproduct", "fixed", "chile"):
        d[c] = (d[c].astype(float) * SHORT_TON / 1000).round(1)
    d["year"] = [int(y[1:]) for y in d.year]
    return d


def aircraft():
    """Thousands of airframes and of engines, 1914-1918."""
    d = load_cited(__file__, "aircraft").drop(columns=["ledger", "country"]).astype(float) / 1000
    d.insert(0, "pos", range(len(d), 0, -1))
    return d.round(1)


def fatality():
    d = load_cited(__file__, "fatality").drop(columns=["ledger", "group"]).astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d


if __name__ == "__main__":
    write_table(nitrogen(), __file__, "nitrogen")
    write_table(aircraft(), __file__, "aircraft")
    write_table(fatality(), __file__, "fatality")
