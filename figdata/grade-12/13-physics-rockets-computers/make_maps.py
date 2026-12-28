"""States that tested an atomic bomb before the end of 1991; borders of 1990, Cliopatria, approximate."""
from atlas import Map

BOMB = ["United States of America", "Union of Soviet Socialist Republics", "United Kingdom", "French Fifth Republic", "People's Republic of China", "Republic of India"]

if __name__ == "__main__":
    m = Map(-125, 155, -12, 72, width=15.0).land()
    for s in BOMB:
        m.polity(s, 1990, "mapA", 0.6)
    m.polity("Japan", 1990, "mapB", 0.6)
    m.lakes()
    m.save(__file__, "bombs1991")
