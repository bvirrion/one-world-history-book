"""Map of chapter 18: the Soviet Union in 1938 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(22, 178, 36, 76, width=12.4).land().lakes()
    m.polity("Union of Soviet Socialist Republics", 1938, "mapA", opacity=0.32)
    m.rivers(["Volga", "Ob", "Lena", "Amur"])
    m.scalebar(1000, corner="se")
    m.save(__file__, "ussr1938")
