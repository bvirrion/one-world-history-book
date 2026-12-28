"""Map of chapter 5: the Soviet Union, 1960, with the Virgin Lands (author's sketch of the ploughed region)."""
from atlas import Map

VIRGIN = [(51, 50.5), (56, 53), (62, 54.8), (70, 55.6), (78, 55.2), (84, 53.6), (82.5, 51.8), (76, 51.2), (70, 50.2), (62, 50.2), (56, 50)]

if __name__ == "__main__":
    m = Map(4, 180, 33, 78, width=15).land()
    m.polity("Union of Soviet Socialist Republics", 1960, "mapA", opacity=0.35)
    m.area(VIRGIN, "omMeth")
    m.lakes().rivers(["Volga", "Ob", "Lena", "Amur"]).scalebar(1000, corner="se").save(__file__, "ussr1960")
