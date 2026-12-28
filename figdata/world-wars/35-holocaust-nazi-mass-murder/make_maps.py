"""Map of chapter 35: Europe in 1942, the area Cliopatria draws as Nazi Germany (with what it occupied) in one light tint."""
from atlas import Map

if __name__ == "__main__":
    m = Map(1, 40, 39.5, 60.5, width=12.4).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB", 0.35)
    m.scalebar(500)
    m.save(__file__, "killing")
