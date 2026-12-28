"""Chapter 38: Africa south of 12 N, about 1450. Kongo from Cliopatria; the others are areas of our own (hatched)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-1, 44, -30, 12, width=10.2).land()
    m.lakes()
    m.rivers(["Niger", "Congo", "Zambezi", "Nile"])
    m.polity("Kingdom of Kongo", 1450, "mapA")
    m.area([(27.0, -17.6), (31.2, -16.8), (33.0, -18.6), (32.4, -21.2), (29.6, -22.4), (26.8, -21.4)], "mapB")
    m.area([(3.4, 7.0), (5.3, 8.3), (5.4, 6.9), (4.3, 6.6)], "mapC")
    m.area([(5.0, 6.7), (6.2, 7.0), (6.5, 5.9), (5.2, 5.8)], "mapD")
    m.area([(29.6, 1.8), (32.2, 1.4), (32.0, -1.0), (30.8, -3.2), (29.4, -2.4)], "mapE")
    m.scalebar(1000, "sw")
    m.save(__file__, "interior1450")
