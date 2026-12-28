"""Chapter 34: births and deaths per 1,000 people, children per woman, growth of the world's population (WDI, from United Nations estimates)."""
from econdata import wdi
from figout import write_table

FERT = {"CHN": "china", "IND": "india", "KOR": "korea", "BRA": "brazil", "NGA": "nigeria"}
RATES = {"IND": "in", "KOR": "kr"}


def wide(code, names):
    w = wdi(code, isos=list(names), since=1960, until=1991)
    return w.pivot(index="year", columns="iso3", values="value").rename(columns=names)[list(names.values())]


def fertility():
    return wide("SP.DYN.TFRT.IN", FERT).round(2).reset_index()


def rates():
    b = wide("SP.DYN.CBRT.IN", RATES).add_prefix("b_")
    d = wide("SP.DYN.CDRT.IN", RATES).add_prefix("d_")
    return b.join(d).round(2).reset_index()


def world():
    """Growth of the world's population: per cent a year, and millions added in the year."""
    p = wdi("SP.POP.TOTL", isos=["WLD"], since=1960, until=1991).set_index("year")["value"]
    t = (p.diff() / 1e6).round(1).to_frame("added")
    t["percent"] = (p.pct_change() * 100).round(2)
    return t.dropna().reset_index()


if __name__ == "__main__":
    write_table(fertility(), __file__, "fertility")
    write_table(rates(), __file__, "rates")
    write_table(world(), __file__, "world")
