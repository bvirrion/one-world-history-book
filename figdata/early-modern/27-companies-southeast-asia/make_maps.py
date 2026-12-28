"""The archipelago in 1700: the Dutch company, the Spanish, the sultanates."""
from atlas import Map

if __name__ == "__main__":
    m = Map(94.5, 133.5, -10.8, 19.8, width=14.4).land()
    for name, c in [("Dutch East India Company", "mapA"), ("Spanish Empire", "mapB"), ("Mataram Sultanate", "mapC"),
                    ("Sultanate of Banten", "mapD"), ("Sultanate of Aceh", "mapE"), ("Sultanate of Johor", "mapC"),
                    ("Sultanate of Brunei", "mapE"), ("Sultanate of Sulu", "mapD")]:
        m.polity(name, 1700, c)
    m.scalebar(500, corner="sw")
    m.save(__file__, "archipelago1700")
