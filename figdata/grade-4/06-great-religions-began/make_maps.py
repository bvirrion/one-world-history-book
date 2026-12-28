"""Map of chapter 22 of Book 1: where four religions began, to carry the ways on which they travelled (to about AD 400)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(4, 122, -10, 48, width=15.5).land().lakes()
    m.rivers(["Yellow River", "Yangtze", "Indus", "Ganges", "Tigris", "Euphrates", "Nile"]).scalebar(1000, "sw")
    m.save(__file__, "religions")
