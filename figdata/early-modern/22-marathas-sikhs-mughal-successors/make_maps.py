"""India in 1758: the Maratha power at its widest, the Durrani empire and the Mughal successor states."""
from atlas import Map

if __name__ == "__main__":
    m = Map(62, 94, 7, 37.5, width=11).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Maratha Empire", 1758, "mapA").polity("Durrani Empire", 1758, "mapB")
    m.polity("Mughal Empire", 1758, "mapC").polity("Hyderabad State", 1758, "mapD")
    m.polity("Nawabs of Bengal", 1758, "mapE").polity("Nawab of Awadh", 1758, "mapF")
    m.polity("Kingdom of Mysore", 1758, "mapG").polity("Carnatic Sultanate", 1758, "mapH")
    m.scalebar(500)
    m.save(__file__, "india1758")
