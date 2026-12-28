"""Chapter 25 of Book 2: slaves in the United States, Cuba and Brazil; registered voters in Louisiana before and after the constitution of 1898."""
from cited import load_cited
from figout import write_table


def slaves(country):
    d = load_cited(__file__, "slaves")
    d = d[d.country == country].copy()
    d["year"] = d["year"].astype(int)
    d["millions"] = (d["slaves"].astype(float) / 1e6).round(3)
    return d[["year", "millions"]]


def voters():
    d = load_cited(__file__, "voters")
    d["before"] = (d["y1897"].astype(float) / 1e3).round(1)
    d["after"] = (d["y1898"].astype(float) / 1e3).round(1)
    d["rank"] = range(len(d), 0, -1)
    return d[["rank", "before", "after"]]


if __name__ == "__main__":
    for c in ("us", "cuba", "brazil"):
        write_table(slaves(c), __file__, "slaves-" + c)
    write_table(voters(), __file__, "voters")
