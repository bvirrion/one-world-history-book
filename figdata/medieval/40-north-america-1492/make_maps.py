"""Chapter 40: North America north of Mexico, about 900-1450 (areas of our own, hatched, after the texts named in the chapter),
and the Southwest with the Chaco region of 1100 (Cliopatria, compared with the great houses named by the National Park Service)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-168, -50, 24, 73, width=15)
    m.land().lakes().rivers(["Mississippi", "Ohio", "Rio Grande"])
    m.line([(-111.5, 47.5), (-108.0, 47.7), (-104.0, 48.0), (-101.3, 47.3), (-100.5, 45.5), (-100.2, 44.4), (-98.5, 42.9), (-96.4, 42.5),
            (-95.9, 41.2), (-94.6, 39.1), (-92.2, 38.6), (-90.1, 38.8)], "blue!45, line width=0.35pt")   # Missouri, schematic
    # towns with mounds: middle and lower Mississippi, lower Ohio, Tennessee, Gulf states
    m.area([(-91.5, 40.6), (-88.0, 40.2), (-85.5, 38.4), (-82.5, 36.4), (-81.2, 34.2), (-82.8, 31.6), (-85.0, 30.3), (-88.5, 30.8), (-91.5, 31.2),
            (-94.0, 33.5), (-93.0, 36.8), (-91.8, 38.8)], "mapA")
    # northern Iroquoian villages: southern Ontario, New York, the Susquehanna, the St Lawrence (Birch and others 2021)
    m.area([(-81.6, 43.0), (-80.2, 44.8), (-77.6, 44.7), (-73.2, 46.0), (-73.6, 43.4), (-76.0, 41.2), (-79.0, 42.4)], "mapC")
    # Pueblo and Sonoran Desert farmers
    m.area([(-113.6, 36.8), (-109.0, 38.2), (-105.4, 36.9), (-105.6, 34.0), (-107.0, 31.6), (-111.0, 31.4), (-113.4, 32.8)], "mapB")
    # Northwest Coast, from south-eastern Alaska to the Columbia
    m.area([(-137.0, 59.4), (-134.0, 59.0), (-129.6, 55.4), (-126.0, 51.6), (-122.0, 48.8), (-122.6, 45.6), (-124.4, 45.6), (-125.2, 48.2),
            (-128.6, 50.6), (-133.4, 53.4), (-134.8, 56.6)], "mapD")
    m.scalebar(1000, "sw")
    m.save(__file__, "north_america")

    s = Map(-114.6, -103.4, 29.6, 38.2, width=11)
    s.land().lakes().rivers(["Rio Grande"])
    s.line([(-109.9, 38.2), (-111.4, 36.9), (-112.1, 36.1), (-114.0, 36.1), (-114.6, 35.6)], "blue!45, line width=0.35pt")   # Colorado, schematic
    s.line([(-103.6, 32.9), (-108.9, 32.9), (-110.2, 33.0), (-111.6, 33.1), (-112.6, 33.3), (-114.0, 32.8), (-114.6, 32.7)][1:], "blue!45, line width=0.35pt")   # Gila
    s.polity("Puebloans - Chaco Regional System", 1100, "mapB")
    s.scalebar(200, "sw")
    s.save(__file__, "southwest1100")
