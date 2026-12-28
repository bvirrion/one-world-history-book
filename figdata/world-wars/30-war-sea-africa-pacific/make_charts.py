"""Chapter 30: Allied and neutral shipping lost and built (OEG Report 51, table 1); causes of Japan's shipping losses (USSBS)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    s = load_cited(__file__, "shipping").drop(columns="ledger")
    s["x"] = range(1, len(s) + 1)
    write_table(s, __file__, "shipping")
    j = load_cited(__file__, "japancause").drop(columns="ledger")
    assert 99 < j.share.astype(float).sum() < 100.5
    j["row"] = range(len(j), 0, -1)
    write_table(j, __file__, "japancause")
