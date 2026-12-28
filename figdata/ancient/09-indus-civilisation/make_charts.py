"""Settled area of three Indus cities (after Khan and Lemmen 2014); the series of cubical weights (after Kenoyer 2008)."""
import pandas as pd
from cited import load_cited
from figout import write_table

CITIES = ("harappa", "mohenjodaro", "dholavira")


def steps(city):
    d = load_cited(__file__, "areas")
    d = d[d.city == city]
    rows, last = [], None
    for a, b, h in d[["start", "end", "hectares"]].astype(float).itertuples(index=False):
        if last is not None and a > last:
            rows.append((last + 1, "nan"))
        rows += [(a, h), (b, h)]
        last = b
    return pd.DataFrame(rows, columns=["year", "hectares"])


def weights():
    u = load_cited(__file__, "weights").units.astype(float)
    return pd.DataFrame({"step": range(1, len(u) + 1), "units": u.values, "grams": (u.values * 0.871).round(2)})


if __name__ == "__main__":
    for c in CITIES:
        write_table(steps(c), __file__, c)
    write_table(weights(), __file__, "weights")
