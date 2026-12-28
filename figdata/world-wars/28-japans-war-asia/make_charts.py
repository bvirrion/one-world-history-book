"""Chapter 28: deaths of the Chinese regular army by year, and Japanese deaths on the China front by two counts (cited)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "deaths")
    assert abs(d.chinese.astype(float).sum() - (1310224 - 48525)) < 1, d.chinese.astype(float).sum()
    write_table(d.drop(columns="ledger"), __file__, "deaths")
    n = load_cited(__file__, "nanjing").drop(columns="ledger")
    n["row"] = range(len(n), 0, -1)
    write_table(n, __file__, "nanjing")
