"""The Green Revolution: cereal yields and output (WDI, FAOSTAT), the area under the new seeds (Dalrymple 1974, cited),
India's grain by decade (Economic Survey 1998-99, cited) and food available per person (Economic Survey 2000-01, cited)."""
from math import log

import pandas as pd
from econdata import faostat_crops, wdi
from figout import write_table

COUNTRIES = {"CHN": "china", "IDN": "indonesia", "IND": "india", "PAK": "pakistan", "MEX": "mexico", "NGA": "nigeria", "SSF": "africa"}

# Dalrymple 1974, summary table: hectares, Asia and North Africa, communist countries left out; crop year ending in
AREA = {1966: (9300, 49400), 1967: (651100, 1034300), 1968: (4123400, 2605000), 1969: (8012700, 4706000),
        1970: (8845100, 7848800), 1971: (11344100, 10201100), 1972: (14083600, 13443400), 1973: (16815500, 15658600)}

# Economic Survey 1998-99, table 8.4: all food grains (cereals and pulses), million hectares, million tonnes
GRAIN = {1950: (97.32, 50.82), 1960: (115.58, 82.02), 1970: (124.32, 108.42), 1980: (126.67, 129.59), 1990: (127.84, 176.39)}

# Economic Survey 2000-01, table 1.18: year: net imports of cereals (million tonnes), cereals, pulses (grams a person a day)
FOOD = {1961: (3.5, 399.7, 69.0), 1962: (3.6, 398.9, 62.0), 1963: (4.6, 384.0, 59.8), 1964: (6.3, 401.0, 51.0), 1965: (7.4, 418.5, 61.6),
        1966: (10.3, 359.9, 48.2), 1967: (8.7, 361.8, 39.6), 1968: (5.7, 404.1, 56.1), 1969: (3.8, 397.8, 47.3), 1970: (3.6, 403.1, 51.9),
        1971: (2.0, 417.6, 51.2), 1972: (-0.5, 419.1, 47.0), 1973: (3.6, 380.5, 41.1), 1974: (5.2, 410.4, 40.8), 1975: (7.5, 365.8, 39.7),
        1976: (0.7, 373.8, 50.5), 1977: (0.1, 386.3, 43.3), 1978: (-0.8, 422.5, 45.5), 1979: (-0.3, 431.8, 44.7), 1980: (-0.5, 379.5, 30.9),
        1981: (0.5, 417.3, 37.5), 1982: (1.6, 415.6, 39.2), 1983: (4.1, 397.8, 39.5), 1984: (2.4, 437.8, 41.9), 1985: (-0.3, 415.6, 38.4),
        1986: (-0.1, 434.2, 43.9), 1987: (-0.4, 435.4, 36.4), 1988: (2.3, 411.8, 36.7), 1989: (0.8, 452.6, 41.9), 1990: (0.0, 435.3, 41.1)}


def series(code):
    d = wdi(code, isos=list(COUNTRIES), since=1961, until=1991)
    v = [c for c in d.columns if c not in ("iso3", "year", "country", "code")][-1]
    return d.pivot(index="year", columns="iso3", values=v).rename(columns=COUNTRIES)


def yields():
    return (series("AG.YLD.CREL.KG") / 1000).round(3)


def per_person():
    """Kilograms of cereals grown per inhabitant and year (rice counted in the husk)."""
    return 1000 * series("AG.PRD.CREL.MT") / series("SP.POP.TOTL")


def newarea():
    return pd.DataFrame([{"year": y, "wheat": w / 1e6, "rice": r / 1e6} for y, (w, r) in AREA.items()])


# Total food grain, million tonnes and kilograms per hectare, crop years beginning in the year given: C. Rangarajan, Review of Agrarian Studies 13:2 (2023), table 1.
GRAIN3 = {
    1951: ((50.82, 522), (51.99, 536), (59.20, 580)), 1960: ((76.67, 662), (82.02, 710), (82.71, 706)),
    1970: ((99.50, 805), (108.42, 872), (105.17, 858)), 1990: ((171.04, 1349), (176.39, 1380), (168.38, 1382)),
}


def split3(a, b):
    """The same as split, between averages of three crop years around a and b."""
    t0, t1 = (sum(p for p, _ in GRAIN3[k]) for k in (a, b))
    h0, h1 = (sum(p / y for p, y in GRAIN3[k]) for k in (a, b))
    return t1 / t0, log(h1 / h0) / log(t1 / t0)


def split(a, b):
    """Growth of India's food grains between two years: factor, and the share due to more land (the rest: more grain per hectare)."""
    (h0, t0), (h1, t1) = GRAIN[a], GRAIN[b]
    return t1 / t0, log(h1 / h0) / log(t1 / t0)


def food():
    d = pd.DataFrame([{"year": y, "imports": i, "cereals": c, "pulses": p} for y, (i, c, p) in FOOD.items()])
    d["period"] = 1961 + 5 * ((d.year - 1961) // 5)
    return d


def india_crops():
    out = {}
    for item in ("Wheat", "Rice", "Millet", "Sorghum"):
        d = faostat_crops(item=item, element="Production")
        out[item] = d[d.Area == "India"].set_index("Year").Value / 1e6
    return pd.DataFrame(out)


if __name__ == "__main__":
    write_table(yields().reset_index(), __file__, "yields")
    write_table(newarea().round(4), __file__, "hyvarea")
    write_table(food().drop(columns="period"), __file__, "food")
    print(per_person().loc[[1961, 1965, 1970, 1980, 1991]].round(0))
    print({k: split(*k) for k in ((1950, 1960), (1960, 1970), (1970, 1980), (1970, 1990))})
    print({k: split3(*k) for k in ((1951, 1960), (1970, 1990))})
    print(food().groupby("period")[["imports", "cereals", "pulses"]].mean().round(1))
    print(india_crops().loc[[1961, 1965, 1966, 1970, 1991]].round(1))
