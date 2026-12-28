"""Southeast Asia about 1950 with the powers that had ruled it; Java and Sumatra in 1948, the Republic and the land held by the Dutch.

Cliopatria gives Indonesia of 1950 with the west of New Guinea, which the Netherlands kept until 1962: that part is hatched here."""
from atlas import Map, polity

if __name__ == "__main__":
    m = Map(91, 142, -11.5, 24.5, width=15).land()
    m.polity("Republic of Indonesia", 1950, "mapA", 0.55).polity("Burma", 1950, "mapB", 0.55).polity("Republic of the Philippines", 1950, "mapC", 0.55)
    m.polity("British Colonial Empire", 1950, "mapD", 0.55).polity("French Indochina", 1950, "mapE", 0.45).polity("Kingdom of Thailand", 1950, "black", 0.12)
    for poly in polity("Republic of Indonesia", 1950):
        ring = max(poly, key=len)
        x, y = sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)
        if x > 134 and y > -8.5 and len(ring) > 40:
            m.area(ring[:-1], "mapF")
    m.scalebar(500).save(__file__, "seasia1950")

    j = Map(94.5, 116.5, -9.2, 6.2, width=13).land()
    j.polity("Dutch East Indies", 1948, "mapB", 0.35).polity("Republic of Indonesia", 1948, "mapA", 0.7)
    j.scalebar(250).save(__file__, "republic1948")
