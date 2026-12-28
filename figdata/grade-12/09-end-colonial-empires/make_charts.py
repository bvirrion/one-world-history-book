"""Charts of chapter 37: members of the United Nations, output per person of six countries."""
import pandas as pd
from econdata import maddison
from figout import write_table

# States admitted each year, own count from https://www.un.org/en/about-us/member-states (opened 2026-12-24).
# The page lists the members of today: Czechoslovakia and Yugoslavia (founders) are added in 1945, the second German state in 1973
# (it left in 1990), and Syria is taken out for its union with Egypt, 1958 to 1960.
TODAY = {1945: 49, 1946: 4, 1947: 2, 1948: 1, 1949: 1, 1950: 1, 1955: 16, 1956: 4, 1957: 2, 1958: 1, 1960: 17, 1961: 4, 1962: 6, 1963: 2,
         1964: 3, 1965: 3, 1966: 4, 1968: 3, 1970: 1, 1971: 5, 1973: 2, 1974: 3, 1975: 6, 1976: 3, 1977: 2, 1978: 2, 1979: 1, 1980: 2,
         1981: 3, 1983: 1, 1984: 1, 1990: 2, 1991: 7}
AFRICA = {1945: 4, 1955: 1, 1956: 3, 1957: 1, 1958: 1, 1960: 16, 1961: 3, 1962: 4, 1963: 1, 1964: 2, 1965: 1, 1966: 2, 1968: 3, 1974: 1,
          1975: 4, 1976: 2, 1977: 1, 1980: 1, 1990: 1}
SIX = ["MYS", "DZA", "IDN", "IND", "GHA", "COD"]


def members():
    total, africa, rows = 2, 0, []
    for y in range(1945, 1992):
        total += TODAY.get(y, 0)
        africa += AFRICA.get(y, 0)
        extra = (1 if 1973 <= y < 1990 else 0) - (1 if 1958 <= y < 1961 else 0)
        rows.append((y, total + extra, africa))
    return pd.DataFrame(rows, columns=["year", "all", "africa"])


def output():
    d = maddison(SIX, since=1950, until=1991)
    return d.pivot(index="year", columns="iso3", values="gdppc").reset_index()


if __name__ == "__main__":
    write_table(members(), __file__, "members")
    write_table(output(), __file__, "output")
