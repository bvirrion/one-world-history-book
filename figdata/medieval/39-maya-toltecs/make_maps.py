"""Chapter 39: Mexico and the Maya lands. The Maya lowlands are an area of our own (hatched), after the towns named in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-101, -85.5, 13.2, 22.6, width=13)
    m.land().lakes()
    m.area([(-90.4, 21.2), (-88.2, 21.6), (-86.9, 21.4), (-87.5, 19.6), (-88.1, 18.2), (-88.5, 16.4), (-88.9, 14.6), (-89.6, 14.7),
            (-90.3, 15.9), (-91.6, 16.4), (-92.5, 17.3), (-91.6, 18.4), (-90.6, 19.4)], "mapB")
    m.scalebar(300, "sw")
    m.save(__file__, "maya900")
