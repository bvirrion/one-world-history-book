"""Plays credited to four Athenian playwrights and plays that survive whole."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "plays")
    for c in ("written", "survive"):
        d[c] = d[c].astype(int)
    assert d.survive.sum() == 44
    d["lost"] = d.written - d.survive
    d.insert(0, "row", range(1, len(d) + 1))
    write_table(d.drop(columns="ledger"), __file__, "plays")
