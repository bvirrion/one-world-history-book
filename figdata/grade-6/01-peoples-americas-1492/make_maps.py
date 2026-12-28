"""Map of chapter 29 of Book 1: the Americas about 1500. Aztec and Inca empires (Cliopatria), and four areas of peoples, hatched,
after the maps of Book 4, chapters 39 to 42: Maya lands, Iroquoian villages, farmers of the south-west, bison hunters of the Plains."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-128, -34, -40, 54, width=9.6).land()
    m.polity("Aztec Triple Alliance", 1518, "mapA")
    m.polity("Inca Empire", 1525, "mapB")
    m.lakes()
    m.area([(-92.3, 14.9), (-91.6, 18.3), (-90.5, 20.9), (-87.2, 21.4), (-87.8, 18.2), (-88.4, 15.8), (-90.2, 14.2)], "mapC")
    m.area([(-83.0, 42.6), (-79.6, 44.8), (-74.4, 45.4), (-73.6, 42.8), (-77.0, 41.2), (-81.5, 41.4)], "mapD")
    m.area([(-113.6, 33.0), (-112.0, 37.0), (-107.5, 37.6), (-104.8, 36.4), (-105.8, 32.4), (-109.8, 31.6)], "mapE")
    m.area([(-104.5, 48.5), (-98.0, 48.5), (-97.6, 40.0), (-99.0, 33.0), (-103.0, 33.0), (-104.2, 40.0)], "mapH")
    m.scalebar(1000, "sw")
    m.save(__file__, "americas")
