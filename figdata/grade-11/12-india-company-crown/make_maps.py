"""Map of chapter 26 of Book 2: the lands under the Company in 1805 and in 1857. Places are in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 100, 5.5, 36, width=10.5).land().lakes().rivers(["Ganges", "Indus", "Brahmaputra", "Irrawaddy"])
    m.polity("British East India Company", 1857, "mapA", opacity=0.3)
    m.polity("Kashmir and Jammu", 1857, "mapA", opacity=0.3)
    m.polity("British East India Company", 1805, "mapA", opacity=0.55)
    m.polity("Kingdom of Nepal", 1857, "mapB", opacity=0.45)
    m.scalebar(500, "sw")
    m.save(__file__, "company")
