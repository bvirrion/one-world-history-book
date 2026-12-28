"""Length of Rome's aqueducts below and above ground (Frontinus 5-15, in paces of 1.48 m), in km."""
from cited import load_cited
from figout import write_table

PACE_KM = 0.00148

if __name__ == "__main__":
    d = load_cited(__file__, "aqueducts")
    d["below_km"] = (d.below * PACE_KM).round(1)
    d["above_km"] = (d.above * PACE_KM).round(1)
    total = (d.below + d.above).sum()
    assert abs(total * PACE_KM - 403.6) < 0.1
    assert 0.12 < d.above.sum() / total < 0.14
    d["y"] = range(len(d), 0, -1)
    write_table(d[["y", "name", "below_km", "above_km"]], __file__, "aqueducts")
