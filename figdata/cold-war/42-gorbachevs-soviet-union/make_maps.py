"""The Soviet Union 1986-1990 with the places of unrest, and Afghanistan in the 1980s (positions read from an atlas)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(18, 92, 36, 64, width=13.5).land()
    m.polity("Union of Soviet Socialist Republics", 1988, "mapA", 0.35)
    m.scalebar(1000).save(__file__, "union")
    # 1975: from 1980 Cliopatria draws the garrison towns in Afghanistan as Soviet territory
    m = Map(59, 76, 28.5, 39.5, width=10.5).land()
    m.polity("Union of Soviet Socialist Republics", 1975, "mapA", 0.45)
    m.polity("Islamic Republic of Pakistan", 1988, "mapC", 0.45)
    m.polity("Islamic Republic of Iran", 1988, "mapE", 0.45)
    m.scalebar(200).save(__file__, "afghanistan")
