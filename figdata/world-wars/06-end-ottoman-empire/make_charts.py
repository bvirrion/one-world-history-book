"""Published estimates of the Armenian dead of 1915-16, and income per person in Turkey and Greece (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def estimates():
    """Thousands of dead; pos counts from the top."""
    d = load_cited(__file__, "estimates").drop(columns=["ledger", "who"])
    d = d.astype(float) / 1000
    d["width"] = d.high - d.low
    d.insert(0, "pos", range(len(d), 0, -1))
    return d


def income():
    m = maddison()
    m = m[m.iso3.isin(["TUR", "GRC"]) & m.year.between(1913, 1939)]
    d = m.pivot(index="year", columns="iso3", values="gdppc").dropna(subset=["TUR"]).round(0)
    return d.reset_index()


if __name__ == "__main__":
    write_table(estimates(), __file__, "estimates")
    write_table(income(), __file__, "income")
