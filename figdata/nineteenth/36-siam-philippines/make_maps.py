"""Maps of chapter 36 of Book 6: Siam in 1911 with the lands it and its tributaries held in 1870 (Cliopatria); the Philippines, places only."""
from atlas import Map

if __name__ == "__main__":
    m = Map(92, 111, 0.5, 24, width=7.2).land()
    m.polity("British Raj", 1911, "mapB", opacity=0.4)
    m.polity("British Colonial Empire", 1911, "mapB", opacity=0.4)
    m.polity("French Indochina", 1911, "mapD", opacity=0.4)
    m.polity("Rattanakosin Kingdom", 1911, "mapE", opacity=0.75)
    for p in ("Rattanakosin Kingdom", "Kingdom of Luang Phrabang", "Kingdom of Champasak", "Nakhon Chiang Mai",
              "Sultanate of Kedah", "Kelantan", "Sultanate of Terengganu"):
        m.polity(p, 1870, "mapH", opacity=0.0, dashed=True)
    m.scalebar(300)
    m.save(__file__, "siam")
    n = Map(115.5, 129.5, 4.5, 20, width=7.4).land()
    n.scalebar(200)
    n.save(__file__, "phil")
