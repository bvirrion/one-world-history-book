"""Moves of ten physicists who left Germany and Italy, 1933-39, straight lines between the towns named in their biographies."""
from atlas import Map

PLACES = {
    "Berlin": (13.40, 52.52), "Göttingen": (9.93, 51.53), "Hamburg": (9.99, 53.55), "Tübingen": (9.05, 48.52), "Rome": (12.50, 41.90), "Palermo": (13.36, 38.12),
    "Cambridge": (0.12, 52.21), "Oxford": (-1.26, 51.75), "Manchester": (-2.24, 53.48), "London": (-0.13, 51.51), "Copenhagen": (12.57, 55.68), "Stockholm": (18.07, 59.33),
    "New York": (-73.96, 40.81), "Princeton": (-74.66, 40.35), "Baltimore": (-76.61, 39.29), "Pittsburgh": (-79.99, 40.44), "Ithaca": (-76.50, 42.44),
}
MOVES = {  # ledger war:moves
    "Einstein": ["Berlin", "Princeton"], "Franck": ["Göttingen", "Baltimore"], "Stern": ["Hamburg", "Pittsburgh"], "Fermi": ["Rome", "New York"],
    "Born": ["Göttingen", "Cambridge"], "Schrödinger": ["Berlin", "Oxford"], "Bethe": ["Tübingen", "Manchester", "Ithaca"],
    "Frisch": ["Hamburg", "London", "Copenhagen"], "Meitner": ["Berlin", "Stockholm"],
}


def pts(name):
    return [PLACES[p] for p in MOVES[name]]


if __name__ == "__main__":
    m = Map(-92, 33, 34, 63, width=15).land().polity("Weimar Republic", 1935, "mapA", 0.45).polity("Kingdom of Italy", 1935, "mapE", 0.45)
    for n in ("Einstein", "Franck", "Stern"):
        m.line(pts(n), "omDef, line width=0.9pt")
    m.line(pts("Fermi"), "omProp, line width=1.1pt, dashed")
    m.line(pts("Bethe"), "omMeth, line width=0.9pt, dash dot")
    m.save(__file__, "atlantic")
    e = Map(-6, 24, 47, 61, width=11).land().polity("Weimar Republic", 1935, "mapA", 0.45)
    for n in ("Einstein", "Franck", "Stern"):
        e.line(pts(n), "omDef!55, line width=0.7pt")
    for n in ("Born", "Schrödinger", "Meitner"):
        e.line(pts(n), "omThm, line width=1.2pt")
    e.line(pts("Frisch"), "omEvidence, line width=1.2pt, dashed")
    e.line(pts("Bethe"), "omMeth, line width=1pt, dash dot")
    e.save(__file__, "europe")
