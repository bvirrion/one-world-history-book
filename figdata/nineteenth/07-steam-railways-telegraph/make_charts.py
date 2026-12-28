"""Railway length of five countries 1840-1900 and the capital authorised in the mania."""
import pandas as pd
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "rail")
    for _, row in r.iterrows():
        f = 1.609344 if row.unit == "mile" else 1.0
        write_table(pd.DataFrame({"year": [1840, 1860, 1880, 1900],
                                  "km": [float(row[c]) * f / 1000 for c in ("y1840", "y1860", "y1880", "y1900")]}), __file__, "rail_" + row.country)
    write_table(load_cited(__file__, "mania")[["year", "million"]], __file__, "mania")
