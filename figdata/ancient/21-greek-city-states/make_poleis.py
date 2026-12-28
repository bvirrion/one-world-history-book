"""Number of poleis by size of territory (Hansen 2008), attested and extrapolated to 1,000."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "poleis")
    for c in ("attested", "added"):
        d[c] = d[c].astype(int)
    assert d.attested.sum() == 636 and d.added.sum() == 364
    d.insert(0, "row", range(1, len(d) + 1))
    write_table(d.drop(columns="ledger"), __file__, "poleis")
