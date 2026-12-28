"""Chapter 49 of Book 1: Europe in 1938 with the four states of the chapter (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10.5, 56, 34.8, 62, width=13.4).land().lakes()
    m.polity("Union of Soviet Socialist Republics", 1938, "mapA")
    m.polity("Nazi Germany", 1938, "mapB")
    m.polity("Kingdom of Italy", 1938, "mapC")
    for name in ("Second Spanish Republic", "Spanish Nationalists"):
        m.polity(name, 1938, "mapD", opacity=0.45)
    m.scalebar(500)
    m.save(__file__, "europe1938")
