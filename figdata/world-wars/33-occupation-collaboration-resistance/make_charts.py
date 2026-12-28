"""Chart of chapter 33: people from abroad and camp prisoners at work in the German Reich, by status, and the dead among them (Munich Documentation Centre)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    a = load_cited(__file__, "workers").drop(columns="ledger")
    b = load_cited(__file__, "dead").drop(columns="ledger")
    d = a.merge(b, on="group")
    assert abs(sum(d["died"].astype(float)) - 2.7) < 1e-9
    d["row"] = [3, 2, 1]
    write_table(d, __file__, "workers")
