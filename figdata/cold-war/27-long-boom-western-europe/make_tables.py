"""GDP per person 1938-1973 (Maddison 2023), and growth 1950-1973 against the level of 1950 for seventeen countries."""
import pandas as pd
from econdata import maddison
from figout import write_table

LINES = {"DEU": "germany", "FRA": "france", "GBR": "britain", "ITA": "italy", "ESP": "spain", "USA": "usa"}
POINTS = ["AUT", "BEL", "CHE", "DEU", "DNK", "ESP", "FIN", "FRA", "GBR", "GRC", "IRL", "ITA", "NLD", "NOR", "PRT", "SWE", "USA"]


def lines():
    d = maddison(list(LINES), 1938, 1973).pivot(index="year", columns="iso3", values="gdppc")
    return d.rename(columns=LINES)[list(LINES.values())].reset_index()


def catchup():
    d = maddison(POINTS, 1950, 1973).pivot(index="year", columns="iso3", values="gdppc")
    out = pd.DataFrame({"iso": d.columns, "start": d.loc[1950].values,
                        "growth": 100 * ((d.loc[1973] / d.loc[1950]) ** (1 / 23) - 1).values})
    return out.sort_values("start").reset_index(drop=True)


if __name__ == "__main__":
    write_table(lines(), __file__, "gdp")
    write_table(catchup(), __file__, "catchup")
