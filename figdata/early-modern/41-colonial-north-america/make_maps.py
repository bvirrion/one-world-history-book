"""Eastern North America in 1700, before the wars and treaties of the new century."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-97, -57, 26, 51.5, width=14.4).land()
    for name, c in [("English Colonial Empire", "mapA"), ("New France", "mapB"), ("Haudenosaunee", "mapC"),
                    ("Spanish Empire", "mapD")]:
        m.polity(name, 1700, c)
    m.scalebar(500, corner="se")
    m.save(__file__, "namerica1700")
