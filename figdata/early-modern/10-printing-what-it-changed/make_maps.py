"""Seventy-four towns by the year of their first press (EB 1911, Typography): src/presses.csv; no borders drawn."""
from atlas import Map
from cited import load_cited

STYLE = ((1469, "omThm", 2.7), (1479, "omDef", 2.2), (1500, "omProp", 2.2))
PLACES = {
    "Strasbourg": (7.75, 48.58), "Bamberg": (10.89, 49.9), "Subiaco": (13.1, 41.93), "Cologne": (6.96, 50.94),
    "Rome": (12.48, 41.9), "Augsburg": (10.9, 48.37), "Basel": (7.59, 47.56), "Venice": (12.33, 45.44),
    "Nuremberg": (11.08, 49.45), "Paris": (2.35, 48.86), "Speyer": (8.44, 49.32), "Bologna": (11.34, 44.49),
    "Ferrara": (11.62, 44.84), "Florence": (11.25, 43.77), "Milan": (9.19, 45.46), "Naples": (14.25, 40.85),
    "Parma": (10.33, 44.8), "Ulm": (9.99, 48.4), "Utrecht": (5.12, 52.09), "Lyon": (4.84, 45.76),
    "Messina": (15.55, 38.19), "Buda": (19.04, 47.5), "Leuven": (4.7, 50.88), "Genoa": (8.93, 44.41),
    "Turin": (7.69, 45.07), "Valencia": (-0.38, 39.47), "Luebeck": (10.69, 53.87), "Wroclaw": (17.03, 51.11),
    "Zaragoza": (-0.88, 41.65), "Rostock": (12.1, 54.09), "Bruges": (3.22, 51.21), "Brussels": (4.35, 50.85),
    "Toulouse": (1.44, 43.6), "Plzen": (13.38, 49.75), "Westminster": (-0.13, 51.5), "Palermo": (13.36, 38.12),
    "Seville": (-5.98, 37.39), "Oxford": (-1.26, 51.75), "Geneva": (6.14, 46.2), "Prague": (14.42, 50.09),
    "Barcelona": (2.17, 41.39), "Erfurt": (11.03, 50.98), "Salamanca": (-5.66, 40.97), "Caen": (-0.37, 49.18),
    "Leipzig": (12.37, 51.34), "Magdeburg": (11.63, 52.13), "Antwerp": (4.4, 51.22), "Vienna": (16.37, 48.21),
    "Munich": (11.58, 48.14), "Odense": (10.39, 55.4), "Metz": (6.18, 49.12), "Stockholm": (18.07, 59.33),
    "Rennes": (-1.68, 48.11), "Heidelberg": (8.69, 49.41), "Burgos": (-3.7, 42.34), "Muenster": (7.63, 51.96),
    "Rouen": (1.1, 49.44), "Murcia": (-1.13, 37.99), "Constantinople": (28.98, 41.01), "Lisbon": (-9.14, 38.72),
    "Hamburg": (9.99, 53.55), "Dijon": (5.04, 47.32), "Valladolid": (-4.72, 41.65), "Copenhagen": (12.57, 55.68),
    "Cagliari": (9.12, 39.22), "Rijeka": (14.44, 45.33), "Braga": (-8.43, 41.55), "Tours": (0.69, 47.39),
    "Cetinje": (18.92, 42.39), "Granada": (-3.6, 37.18), "Tuebingen": (9.06, 48.52), "Gdansk": (18.65, 54.35),
    "Madrid": (-3.7, 40.42), "Perpignan": (2.9, 42.7),
}

if __name__ == "__main__":
    m = Map(-10, 32, 36, 60, width=14.2).land().lakes().rivers(["Rhine", "Danube", "Po"])
    for r in load_cited(__file__, "presses").itertuples():
        colour, size = next((c, s) for last, c, s in STYLE if r.year <= last)
        lon, lat = PLACES[r.town]
        m.items.append(("line", "\\filldraw[fill=%s, draw=white, line width=0.2pt] (%.2f,%.2f) circle[radius=%.1fpt];"
                        % (colour, lon, lat, size)))
    m.scalebar(500, "se")
    m.save(__file__, "presses")
