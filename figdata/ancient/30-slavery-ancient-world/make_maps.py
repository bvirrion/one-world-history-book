"""Map of chapter 30: the Roman Republic about 100 BC, as a base for markets, sources and revolts."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 45, 28, 52, width=15.4).land().lakes()
    m.polity("Roman Republic", -100, "mapA")
    m.scalebar(500)
    m.save(__file__, "markets")
