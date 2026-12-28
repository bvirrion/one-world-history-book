"""Map of chapter 25 of Book 1: Europe about 1200, places of the chapter (no borders)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-13, 42, 29, 62.5, width=13.5).land().lakes().rivers(["Rhine", "Danube", "Seine", "Loire", "Elbe", "Nile"])
    m.scalebar(1000, "sw")
    m.save(__file__, "europe")
