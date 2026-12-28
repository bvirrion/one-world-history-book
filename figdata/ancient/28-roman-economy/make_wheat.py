"""Difference between the price of wheat at Rome and in six provinces, and distance (Kessler and Temin, in Bransbourg 2012)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "wheat")
    d["km"] = d.km.astype(float) / 1000
    d["gap"] = d.gap.astype(float)
    assert len(d) == 6 and d.km.is_monotonic_increasing
    write_table(d[["km", "gap"]], __file__, "wheat")
