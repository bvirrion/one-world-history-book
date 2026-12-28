"""Chapter 5: the obliquity of the ecliptic as measured and as it was (IAU 1980 formula); scientists and madrasa men among authors by century."""
from cited import load_cited
from figout import write_table
import pandas as pd


def true_minutes(year: float) -> float:
    """Mean obliquity in minutes of arc above 23 degrees (ledger med:obl-true)."""
    t = (year - 2000) / 100
    return (84381.448 - 46.8150 * t - 0.00059 * t**2 + 0.001813 * t**3) / 60 - 23 * 60


if __name__ == "__main__":
    d = load_cited(__file__, "obliquity").drop(columns=["ledger"])
    d["measured"] = (d["minutes"] + d["seconds"] / 60).round(2)
    d["true"] = d["year"].map(true_minutes).round(2)
    d["error"] = (d["measured"] - d["true"]).round(1)
    write_table(d, __file__, "obliquity")
    y = list(range(100, 1501, 50))
    write_table(pd.DataFrame({"year": y, "true": [round(true_minutes(v), 3) for v in y]}), __file__, "true")
    a = load_cited(__file__, "authors").drop(columns=["ledger"])
    a["mid"] = a["century"] + 50
    write_table(a, __file__, "authors")
