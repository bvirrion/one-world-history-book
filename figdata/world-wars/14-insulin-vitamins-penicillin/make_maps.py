"""The way of penicillin 1928-44: straight lines between the places named in the sources."""
from atlas import Map

PLACES = {"London": (-0.13, 51.51), "Oxford": (-1.26, 51.75), "New York": (-74.0, 40.71), "Peoria": (-89.59, 40.69),
          "Algiers": (3.06, 36.75), "Normandy": (-0.6, 49.3), "Delft": (4.36, 52.01)}
OUT = ["London", "Oxford", "New York", "Peoria"]


def pts(names):
    return [PLACES[n] for n in names]


if __name__ == "__main__":
    m = Map(-95, 16, 25, 60, width=15).land()
    m.line(pts(OUT), "omThm, line width=1.1pt")
    m.line([PLACES["Peoria"], (-74.6, 40.2), PLACES["Algiers"]], "omDef, line width=1pt, dashed")
    m.line([(-74.6, 40.2), PLACES["Normandy"]], "omDef, line width=1pt, dashed")
    m.save(__file__, "route")
