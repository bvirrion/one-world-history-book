"""Revenue of Bengal collected 1762-1772, rupees: Shore's figures (in Dutt) and Hastings's letter of 1772 (in Hunter)."""
from cited import load_cited
from figout import write_table


def table():
    return load_cited(__file__, "revenue").drop(columns="ledger")


if __name__ == "__main__":
    t = table()
    t["million"] = t["rupees"] / 1e6
    write_table(t[t.year <= 1765][["year", "million"]], __file__, "shore")
    write_table(t[t.year >= 1768][["year", "million"]], __file__, "hastings")
