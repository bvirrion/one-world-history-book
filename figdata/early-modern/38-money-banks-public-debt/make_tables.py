"""Smith's totals of the British public debt, 1697-1775, and the share prices of 1718-1720 found in the sources."""
from cited import load_cited
from figout import write_table

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def table(stem):
    return load_cited(__file__, stem).drop(columns=["ledger"])


def moment(day):
    """'10 May 1719' -> 1719.36: the year and the part of it gone by; 'mid-May 1718' counts as the 15th."""
    d, month, year = day.replace("mid-", "15 ").split()
    return round(int(year) + (MONTHS.index(month) + (int(d) - 1) / 30) / 12, 3)


def company():
    t = table("company")
    t["time"] = [moment(d) for d in t["day"]]
    return t[["time", "price"]]


def southsea():
    t = table("southsea")
    t["month"] = [MONTHS.index(m) + 1 for m in t["day"]]
    return t[["month", "price"]]


if __name__ == "__main__":
    write_table(table("debt"), __file__, "debt")
    write_table(company(), __file__, "company")
    write_table(southsea(), __file__, "southsea")
