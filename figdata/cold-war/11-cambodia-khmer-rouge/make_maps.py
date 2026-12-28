"""Map of chapter 11: Democratic Kampuchea and its neighbours, 1977."""
from atlas import Map

if __name__ == "__main__":
    m = Map(101.2, 108.6, 9.2, 15.1, width=9.6).land()
    m.polity("Khmer Rouge", 1977, "mapA", opacity=0.4)
    m.lakes().rivers(["Mekong"]).scalebar(100, corner="sw").save(__file__, "cambodia")
