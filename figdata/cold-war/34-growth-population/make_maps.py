"""Largest city of some countries in 1960 and 1990 (WDI EN.URB.LCTY, population of the urban agglomeration). The table gives no names of
cities; they are added here where the largest city was the same at both dates. For Brazil and India only 1990 is drawn."""
from atlas import Map
from econdata import wdi

CITIES = {  # iso3: (lon, lat, name)
    "JPN": (139.7, 35.7, "Tokyo"), "USA": (-74.0, 40.7, "New York"), "MEX": (-99.1, 19.4, "Mexico City"), "KOR": (127.0, 37.6, "Seoul"),
    "EGY": (31.2, 30.0, "Cairo"), "IDN": (106.8, -6.2, "Jakarta"), "NGA": (3.4, 6.5, "Lagos"), "GBR": (-0.1, 51.5, "London"),
    "PER": (-77.0, -12.0, "Lima"), "TUR": (29.0, 41.0, "Istanbul"), "COD": (15.3, -4.3, "Kinshasa"), "CHN": (121.5, 31.2, "Shanghai"),
    "PAK": (67.0, 24.9, "Karachi"), "ARG": (-58.4, -34.6, "Buenos Aires"), "BRA": (-46.6, -23.5, "Sao Paulo"), "IND": (72.8, 19.0, "Bombay"),
    "PHL": (121.0, 14.6, "Manila"),
}
ONLY_1990 = {"BRA", "IND"}
SCALE = 2.3  # radius in points of a city of one million; the area grows with the population


def sizes():
    w = wdi("EN.URB.LCTY", isos=list(CITIES), since=1960, until=1990)
    return (w[w.year.isin([1960, 1990])].pivot(index="iso3", columns="year", values="value") / 1e6).round(2)


if __name__ == "__main__":
    m = Map(-122, 172, -50, 66, width=14.8).land()
    s = sizes().sort_values(1990, ascending=False)
    for iso, r in s.iterrows():
        lon, lat, _ = CITIES[iso]
        big, small = SCALE * r[1990] ** 0.5, SCALE * r[1960] ** 0.5
        m.items.append(("line", f"\\filldraw[fill=omThm, fill opacity=0.35, draw=omThm!80!black, line width=0.4pt] ({lon},{lat}) circle[radius={big:.2f}pt];"))
        if iso not in ONLY_1990:
            m.items.append(("line", f"\\filldraw[fill=omDef, fill opacity=0.75, draw=omDef!80!black, line width=0.3pt] ({lon},{lat}) circle[radius={small:.2f}pt];"))
    for y, size in ((-26, 30), (-38, 10)):  # key: circles of 30 and 10 million
        m.items.append(("line", f"\\draw[black!70, line width=0.4pt] (-112,{y}) circle[radius={SCALE * size ** 0.5:.2f}pt];\n"
                                f"\\node[font=\\scriptsize, anchor=west] at (-104,{y}) {{{size} million}};"))
    m.save(__file__, "cities")
