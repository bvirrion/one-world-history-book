"""World map for five food plants and the lands where people first grew them (schematic areas of Book 3, chapter 3)."""
from atlas import Map

AREAS = {
    "wheat": ([(33.5, 30.5), (36.5, 31), (39, 35.5), (44, 35), (48.5, 31), (50, 33), (45, 38), (38, 39), (34, 37)], "mapC"),
    "millet": ([(105, 34.5), (112, 34), (119, 35.5), (119, 41), (110, 40)], "mapB"),
    "rice": ([(110, 28), (121, 29), (120.5, 32.5), (111, 31.5)], "mapD"),
    "maize": ([(-104, 20.5), (-99, 21.5), (-95.5, 17.5), (-96.5, 16), (-102, 18)], "mapE"),
    "potato": ([(-80.5, -4), (-77, -3.5), (-68, -16), (-71, -17), (-79, -9)], "mapF"),
}

if __name__ == "__main__":
    m = Map(-125, 150, -38, 58, width=14.8).land()
    for ring, colour in AREAS.values():
        m.area(ring, colour)
    m.save(__file__, "plants")
