"""Maps of chapter 30 of Book 6: India in 1805, before the last Maratha war, and in 1857. Places are in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 98, 5, 37, width=6.9).land().lakes().rivers(["Ganges", "Indus", "Brahmaputra", "Irrawaddy"])
    m.polity("British East India Company", 1805, "mapA")
    m.polity("British Ceylon", 1805, "mapA")
    m.polity("Maratha Empire", 1805, "mapC")
    m.polity("Sikh Empire", 1805, "mapB")
    m.scalebar(500)
    m.save(__file__, "india1805")
    n = Map(66, 98, 5, 37, width=6.9).land().lakes().rivers(["Ganges", "Indus", "Brahmaputra", "Irrawaddy"])
    n.polity("British East India Company", 1856, "mapA")
    n.polity("Kashmir and Jammu", 1857, "mapD")
    n.polity("Kingdom of Nepal", 1857, "mapB", opacity=0.4)
    n.scalebar(500)
    n.save(__file__, "india1857")
