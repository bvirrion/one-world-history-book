"""Charts of chapter 42: the promise of 1961 beside total output (Maddison 2023: output per person times people); output per person employed
in three allied countries, European Union = 100 (row cwd:ark)."""
import pandas as pd

from cited import load_cited
from econdata import maddison
from figout import write_table


def total(iso):
    d = maddison()
    d = d[(d.iso3 == iso) & d.year.between(1960, 1980)].sort_values("year")
    t = d.gdppc * d["pop"]
    return pd.DataFrame({"year": d.year, "index": (100 * t / t.iloc[0]).round(1)}).reset_index(drop=True)


def promise():
    # Programme of 1961: "nearly 150 per cent" more in ten years, "about 400 per cent" in twenty (row g12:pl-programme)
    return pd.DataFrame({"year": [1960, 1970, 1980], "index": [100, 250, 500]})


def official():
    # official growth a year 1960-65, 1965-70, 1970-75, 1975-80 (row cwd:growth-est): 6.5, 7.7, 5.7, 4.2 per cent
    v, out = 100.0, [100.0]
    for r in (6.5, 7.7, 5.7, 4.2):
        v *= (1 + r / 100) ** 5
        out.append(round(v, 1))
    return pd.DataFrame({"year": [1960, 1965, 1970, 1975, 1980], "index": out})


if __name__ == "__main__":
    write_table(total("SUN"), __file__, "ussr")
    write_table(total("USA"), __file__, "usa")
    write_table(promise(), __file__, "promise")
    write_table(official(), __file__, "official")
    write_table(load_cited(__file__, "productivity").drop(columns=["ledger"], errors="ignore"), __file__, "productivity")
