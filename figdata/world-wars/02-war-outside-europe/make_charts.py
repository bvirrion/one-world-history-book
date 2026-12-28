"""Merchant tonnage lost month by month (Salter 1921) and carriers dead by territory (Hay and Burke 2025)."""
from cited import load_cited
from figout import write_table

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def tonnage():
    """Thousand gross tons a month; t is the year with the month as a fraction."""
    d = load_cited(__file__, "tonnage")
    d["t"] = [round(int(m[4:]) + (MONTHS.index(m[:3]) + 0.5) / 12, 3) for m in d.month]
    d["tons"] = d.tons.astype(float) / 1000
    return d[["t", "tons"]]


def carriers():
    d = load_cited(__file__, "carriers").drop(columns=["ledger", "territory"])
    d["enlisted"], d["dead"] = d.enlisted.astype(float) / 1000, d.dead.astype(float) / 1000
    d["rate"] = (100 * d.dead / d.enlisted).round(1)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d


if __name__ == "__main__":
    write_table(tonnage(), __file__, "tonnage")
    write_table(carriers(), __file__, "carriers")
