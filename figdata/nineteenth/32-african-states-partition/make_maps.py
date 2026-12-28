"""Map of chapter 32 of Book 6: African states about 1875 (Cliopatria), and four states drawn in outline from descriptions."""
from atlas import Map

BUGANDA = [(31.2, 0.9), (32.6, 1.3), (33.2, 0.4), (32.6, 0.1), (31.9, -0.4), (31.7, -1.0), (31.0, -0.6), (31.2, 0.9)]
SAMORI = [(-10.8, 8.9), (-11.2, 10.6), (-10.0, 12.2), (-8.2, 11.9), (-6.9, 10.6), (-7.6, 9.0), (-9.2, 8.4), (-10.8, 8.9)]
UMAR = [(-11.6, 13.4), (-11.0, 15.2), (-8.2, 15.3), (-5.6, 15.0), (-3.6, 14.4), (-4.6, 13.2), (-7.2, 12.7), (-9.6, 13.0), (-11.6, 13.4)]
LESOTHO = [(27.1, -29.6), (28.2, -28.6), (29.3, -29.3), (28.9, -30.2), (27.8, -30.6), (27.1, -29.6)]
GAZA = [(31.4, -20.0), (34.4, -20.2), (35.2, -22.4), (33.4, -24.8), (32.1, -23.6), (31.4, -20.0)]
NDEBELE = [(26.8, -19.2), (28.6, -18.4), (30.2, -19.6), (29.6, -21.4), (27.8, -21.4), (26.8, -19.2)]

if __name__ == "__main__":
    m = Map(-19, 53, -36, 24, width=10.2).land().lakes().rivers(["Niger", "Nile", "Congo", "Zambezi"])
    m.polity("Sokoto Caliphate", 1875, "mapA", opacity=0.6)
    m.polity("Bornu Empire", 1875, "mapC", opacity=0.5)
    m.polity("Ashanti Empire", 1875, "mapD", opacity=0.55)
    m.polity("Ethiopian Empire", 1875, "mapB", opacity=0.55)
    m.polity("Zululand", 1875, "mapA", opacity=0.7)
    m.polity("Merina Kingdom", 1875, "mapC", opacity=0.45)
    m.polity("South African Republic", 1875, "gray", opacity=0.45)
    m.polity("Free Orange State", 1875, "gray", opacity=0.45)
    for a, c in ((BUGANDA, "mapD"), (SAMORI, "mapB"), (UMAR, "mapC"), (LESOTHO, "mapB"), (GAZA, "mapD"), (NDEBELE, "mapA")):
        m.area(a, c)
    m.scalebar(1000)
    m.save(__file__, "states")
