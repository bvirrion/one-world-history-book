"""Map of chapter 38 of Book 6: China proper and its neighbours in 1861, with the areas held by the Taiping and by the Panthay sultanate (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(96, 136, 18, 46, width=12.0).land()
    m.polity("Qing Dynasty", 1861, "mapE", opacity=0.55)
    m.polity("Taiping Heavenly Kingdom", 1861, "mapA", opacity=0.65)
    m.polity("Panthay Rebellion", 1861, "mapC", opacity=0.6)
    m.scalebar(500)
    m.save(__file__, "china")
