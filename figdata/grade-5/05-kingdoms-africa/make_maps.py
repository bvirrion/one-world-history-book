"""Map of chapter 27 of Book 1: kingdoms of Africa, each at its own time (Cliopatria), with two caravan roads,
the Swahili coast and the Zimbabwe plateau hatched."""
from atlas import Map

ROADS = [
    [(-4.28, 31.28), (-5.0, 23.6), (-7.03, 17.3), (-7.97, 15.77)],   # Sijilmasa, Taghaza, Walata, Kumbi Saleh
    [(-0.04, 16.27), (6.6, 17.4), (-0.2, 27.0), (-4.28, 31.28)],     # Gao, Takedda, Tuat, Sijilmasa
]

if __name__ == "__main__":
    m = Map(-19, 60, -27, 36, width=12.0).land()
    m.polity("Mali Empire", 1350, "mapB", opacity=0.4)
    m.polity("Ghana Empire", 1050, "mapA", opacity=0.65)
    m.polity("Kingdom of Axum", 350, "mapD", opacity=0.5)
    m.lakes().rivers(["Niger", "Nile"])
    m.area([(45.3, 2.6), (43.0, -0.6), (40.7, -2.4), (39.6, -4.4), (39.0, -6.6), (39.4, -9.0), (40.0, -10.6), (41.3, -10.6),
            (40.9, -7.0), (40.8, -4.4), (42.2, -2.2), (44.3, -0.4), (46.4, 2.2)], "mapC")
    m.area([(27.5, -17.6), (31.0, -16.8), (33.0, -18.6), (32.4, -21.2), (29.6, -22.4), (27.2, -20.6)], "mapE")
    for road in ROADS:
        m.line(road, "black!75, dashed, line width=0.6pt")
    m.line([(30.93, -20.27), (34.74, -20.15)], "black!75, dashed, line width=0.6pt")
    m.scalebar(1000, "sw")
    m.save(__file__, "africa")
