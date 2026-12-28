"""Chapter 5 of Book 6: Europe after the Congress of Vienna; the border of the German Confederation is drawn by hand after descriptions."""
import atlas
from atlas import Map

# Cliopatria 1815-1819: the polygon filed as "German Confederation" is in fact the kingdom of Prussia (Rhineland to Königsberg), and
# "Austrian Empire" holds a polygon over Tuscany, a grand duchy of its own under a Habsburg: coloured as Prussia, and left out.
_polity = atlas.polity
atlas.polity = lambda name, year: [q for q in _polity(name, year)
                                   if not (name == "Austrian Empire" and max(p[0] for p in q[0]) < 13)]

STATES = {"Austrian Empire": "mapE", "German Confederation": "mapB", "Russian Empire": "mapC", "Bourbon Kingdom of France": "mapA",
          "Netherlands": "mapF", "Kingdom of Sardinia": "mapG", "Kingdom of the Two Sicilies": "mapD", "Ottoman Empire": "mapH"}

BORDER = [(10.0, 54.9), (8.7, 54.9), (8.6, 53.9), (7.1, 53.4), (7.1, 52.3), (6.7, 51.9), (6.0, 51.6), (6.1, 50.7), (5.5, 49.6), (6.4, 49.4),
          (8.1, 49.0), (7.6, 47.6), (9.5, 47.5), (9.6, 47.0), (10.5, 46.8), (10.6, 45.8), (11.7, 46.4), (13.4, 46.5), (13.5, 45.6), (14.4, 45.3),
          (15.6, 45.8), (16.1, 46.7), (17.1, 47.9), (17.2, 48.8), (18.6, 49.5), (19.4, 50.0), (18.3, 50.9), (17.6, 51.6), (16.1, 51.8), (15.7, 52.4),
          (16.5, 53.2), (17.6, 54.7)]

if __name__ == "__main__":
    m = Map(-10, 33, 36, 60, width=12.2).land().lakes()
    for name, colour in STATES.items():
        m.polity(name, 1816, colour)
    m.line(BORDER)
    m.scalebar(400)
    m.save(__file__, "europe-1815")
