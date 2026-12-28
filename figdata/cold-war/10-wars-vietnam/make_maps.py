"""Map of chapter 10: the two Vietnamese states with Laos and Cambodia, 1965."""
from atlas import Map

if __name__ == "__main__":
    m = Map(99.5, 111, 8, 24, width=8.4).land()
    m.polity("Democratic Republic of Vietnam", 1965, "mapB", opacity=0.4)
    m.polity("Republic of Vietnam", 1965, "mapA", opacity=0.4)
    m.polity("Kingdom of Laos", 1965, "mapC", opacity=0.18)
    m.lakes().rivers(["Mekong"]).scalebar(200, corner="se").save(__file__, "vietnam")
