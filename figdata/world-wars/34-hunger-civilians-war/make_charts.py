"""Chart of chapter 34: wholesale price of coarse rice in Calcutta, January 1941 to August 1943 (Famine Inquiry Commission)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "rice").drop(columns="ledger")
    p = d["price"].astype(float)
    assert p.is_monotonic_increasing is False and 5.6 < p.iloc[-1] / p.iloc[0] < 5.8
    write_table(d, __file__, "rice")
