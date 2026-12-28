"""Chapter 33: life expectancy (WDI); smallpox in India by month (Fenner et al. 1988, tables 15.20, 15.21, 15.31);
the streptomycin trial of 1948 (British Medical Journal, 30 October 1948, p. 779)."""
import pandas as pd
from econdata import wdi
from figout import write_table

INDIA = {
    1973: [6365, 7238, 9122, 10764, 10418, 5571, 4108, 2826, 1525, 12908, 7700, 9569],
    1974: [9353, 14764, 19554, 23684, 48833, 25588, 20985, 14336, 4674, 3806, 1533, 893],
    1975: [1010, 212, 84, 81, 47, 2, 0, 0, 0, 0, 0, 0],
}
PRINTED_TOTAL = {1973: 88114, 1974: 188003, 1975: 1436}
# bacteriological score of 51 patients of the streptomycin group, by month after admission (higher = fewer bacilli)
SCORE = [66, 111, 115, 127, 105, 104, 94]
LIFE = {"IND": "india", "KOR": "korea", "NGA": "nigeria", "USA": "usa"}


def smallpox():
    rows = [(y + (m + 0.5) / 12, v / 1000) for y, vs in INDIA.items() for m, v in enumerate(vs)]
    return pd.DataFrame(rows, columns=["year", "thousands"])


def life():
    w = wdi("SP.DYN.LE00.IN", isos=list(LIFE), since=1960, until=1991)
    return w.pivot(index="year", columns="iso3", values="value").rename(columns=LIFE).reset_index()[["year", *LIFE.values()]]


if __name__ == "__main__":
    write_table(smallpox(), __file__, "smallpox")
    write_table(life().round(2), __file__, "life")
    write_table(pd.DataFrame({"month": range(7), "score": SCORE}), __file__, "score")
