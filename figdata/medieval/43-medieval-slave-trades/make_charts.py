"""Slaves taken across the Sahara a year (Lovejoy), four totals to 1500, and the origins in the register of Florence."""
from cited import load_cited
from figout import write_table


def numbered(name):
    r = load_cited(__file__, name).drop(columns=["ledger"])
    r["y"] = range(1, len(r) + 1)
    write_table(r, __file__, name)


if __name__ == "__main__":
    r = load_cited(__file__, "sahara")
    r["thousands"] = r["people"] / 1000
    steps = r[["start", "thousands"]].rename(columns={"start": "year"})
    steps.loc[len(steps)] = [r["end"].iloc[-1], r["thousands"].iloc[-1]]
    steps["year"] = steps["year"].astype(int)
    write_table(steps, __file__, "sahara")
    numbered("authors")
    numbered("florence")
