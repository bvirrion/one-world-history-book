"""Chart of chapter 35: the murdered Jews of Europe by manner and place of killing, in thousands (US Holocaust Memorial Museum)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "manner").drop(columns="ledger")
    low = d["count"].astype(float).sum()
    assert 5700 < low < 5800 and 5900 < low + d["extra"].astype(float).sum() < 6000  # the museum's rounded "six million"
    d["row"] = range(len(d), 0, -1)
    centres = d[d["row"].between(3, 7)]["count"].astype(float).sum()
    assert 2650 < centres < 2710
    write_table(d, __file__, "manner")
