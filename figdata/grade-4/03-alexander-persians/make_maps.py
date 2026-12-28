"""Map of chapter 19 of Book 1: the Persian Empire about 490 BC, to carry the king's road and Alexander's march."""
from atlas import Map

if __name__ == "__main__":
    m = Map(18, 80, 19, 45.5, width=15).land().lakes()
    m.polity("Achaemenid Empire", -490, "omThm", 0.22)
    m.scalebar(500)
    m.save(__file__, "empire")
