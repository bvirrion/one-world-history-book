"""Map of chapter 16: the Horn of Africa in 1935 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(32, 52, -1, 19, width=10.2).land().lakes().rivers()
    m.polity("Italian Africa", 1935, "mapA", opacity=0.55)
    m.polity("Ethiopian Empire", 1935, "mapB", opacity=0.45)
    m.scalebar(300, corner="se")
    m.save(__file__, "horn1935")
