"""Federal money (JST), crime rates (Statistical Abstract 2003, table HS-23) and voter registration (Civil Rights Commission 1975, table 3)."""
import pandas as pd
from econdata import jst
from figout import write_table

# Offences known to the police per 100,000 people: murder (and non-negligent manslaughter), all violent crime.
CRIME = {1960: (5.1, 160.9), 1961: (4.8, 158.1), 1962: (4.6, 162.3), 1963: (4.6, 168.2), 1964: (4.9, 190.6), 1965: (5.1, 200.2),
         1966: (5.6, 220.0), 1967: (6.2, 253.2), 1968: (6.9, 298.4), 1969: (7.3, 328.7), 1970: (7.9, 363.5), 1971: (8.6, 396.0),
         1972: (9.0, 401.0), 1973: (9.4, 417.4), 1974: (9.8, 461.1), 1975: (9.6, 487.8), 1976: (8.8, 467.8), 1977: (8.8, 475.9),
         1978: (9.0, 497.8), 1979: (9.7, 548.9), 1980: (10.2, 596.6), 1981: (9.8, 594.3), 1982: (9.1, 571.1), 1983: (8.3, 537.7),
         1984: (7.9, 539.2), 1985: (8.0, 556.8), 1986: (8.6, 620.1), 1987: (8.3, 612.5), 1988: (8.5, 640.6), 1989: (8.7, 666.9),
         1990: (9.4, 729.6), 1991: (9.8, 758.2)}
# Per cent of black people of voting age registered: March 1965, September 1967.
VOTERS = [("Mississippi", 6.7, 59.8), ("Alabama", 19.3, 51.6), ("Georgia", 27.4, 52.6), ("Louisiana", 31.6, 58.9),
          ("South Carolina", 37.3, 51.2), ("Virginia", 38.3, 55.6), ("North Carolina", 46.8, 51.3)]


def budget():
    d = jst()
    d = d[(d.iso3 == "USA") & d.year.between(1948, 1990)]
    return pd.DataFrame({"year": d.year, "spending": 100 * d.expenditure / d.gdp, "revenue": 100 * d.revenue / d.gdp,
                         "debt": 100 * d.debtgdp}).round(2)


def crime():
    return pd.DataFrame([(y, m, v) for y, (m, v) in CRIME.items()], columns=["year", "murder", "violent"])


def voters():
    return pd.DataFrame([(i + 1, s, a, b) for i, (s, a, b) in enumerate(VOTERS)], columns=["n", "state", "before", "after"])


if __name__ == "__main__":
    write_table(budget(), __file__, "budget")
    write_table(crime(), __file__, "crime")
    write_table(voters(), __file__, "voters")
