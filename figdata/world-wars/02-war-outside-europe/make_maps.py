"""Maps of chapter 2: Africa in 1914 (Cliopatria) and the places of the war outside Europe (coast only)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-19, 60, -36, 38, width=10.6).land().lakes()
    m.polity("German Africa", 1914, "mapA", opacity=0.75)
    m.polity("British Africa", 1914, "mapB", opacity=0.3)
    m.polity("French Africa", 1914, "mapB", opacity=0.3)
    m.polity("Belgian Congo", 1914, "mapB", opacity=0.3)
    m.scalebar(1000)
    m.save(__file__, "africa1914")
    m = Map(-85, 165, -56, 66, width=15).land()
    m.save(__file__, "world")
