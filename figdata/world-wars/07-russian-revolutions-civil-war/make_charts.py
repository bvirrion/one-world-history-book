"""Votes for the Constituent Assembly, November 1917 (Svyatitsky's count), and income per person (Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def votes():
    d = load_cited(__file__, "votes")[["place", "sr", "bol"]]
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "sr", "bol"]].astype(float)


def income():
    m = maddison()
    m = m[(m.iso3 == "SUN") & m.year.between(1913, 1928)]
    d = m[["year", "gdppc"]].dropna().round(0)
    d["pop"] = (m["pop"] / 1000).round(1)
    return d.reset_index(drop=True)


if __name__ == "__main__":
    write_table(votes(), __file__, "votes")
    write_table(income(), __file__, "income")
