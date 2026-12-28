"""Prices of fifteen slaves of the metic Kephisodoros, sold at Athens after 415 BC (IG I3 421); the sixteenth price is damaged."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "prices")
    assert len(d) == 15 and d.price.sum() == 2427
    assert abs(d.price.mean() - 161.8) < 0.05
    d = d.sort_values("price", ascending=False, kind="stable").reset_index(drop=True)
    d["y"] = range(len(d), 0, -1)
    write_table(d[["y", "who", "price"]], __file__, "prices")
