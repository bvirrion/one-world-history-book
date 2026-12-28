"""Chapter 23 of Book 6: income per head of Russia, Germany and Austria 1870-1913; migrants to Asiatic Russia 1906-1911."""
from pathlib import Path

import pandas as pd
from econdata import maddison
from figout import write_table

COUNTRIES = {"SUN": "russia", "DEU": "germany", "AUT": "austria"}
SRC = Path(__file__).parent / "src"


def income():
    d = maddison(list(COUNTRIES), 1870, 1913)
    return d.pivot(index="year", columns="iso3", values="gdppc").rename(columns=COUNTRIES).round(0).reset_index()


def migrants():
    return pd.read_csv(SRC / "migrants.csv")[["year", "went", "returned"]]


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(migrants(), __file__, "migrants")
