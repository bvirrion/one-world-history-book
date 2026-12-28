"""Map 1: centres of domestication, schematic hatched areas. Map 2: spread of farming from south-west Asia into Europe."""
from atlas import Map

CENTRES = {
    "sw_asia": [(33.5, 30.5), (36.5, 31), (39, 35.5), (44, 35), (48.5, 31), (50, 33), (45, 38), (38, 39), (34, 37)],
    "n_china": [(105, 34.5), (112, 34), (119, 35.5), (119, 41), (110, 40)],
    "yangtze": [(110, 28), (121, 29), (120.5, 32.5), (111, 31.5)],
    "newguinea": [(141, -5), (146, -7.5), (147, -6.2), (142, -3.6)],
    "mexico": [(-104, 20.5), (-99, 21.5), (-95.5, 17.5), (-96.5, 16), (-102, 18)],
    "andes": [(-80.5, -4), (-77, -3.5), (-68, -16), (-71, -17), (-79, -9)],
    "e_america": [(-93, 40), (-83, 41), (-83, 35), (-92, 34)],
    "w_africa": [(-9, 15), (3, 16.5), (3, 19), (-9, 18)],
    "e_sahara": [(26, 12), (35, 13), (35, 17.5), (26, 17.5)],
}
WALK = [(33.5, 30.5), (36.5, 31), (39, 35.5), (44, 35), (48.5, 31.5), (49.5, 33.5), (45, 38), (38, 39), (35.5, 37)]

if __name__ == "__main__":
    m = Map(-125, 165, -38, 58, width=15.5).land()
    for a in CENTRES.values():
        m.area(a, "mapC")
    m.save(__file__, "centres")
    m = Map(-11, 52, 28.5, 57, width=14.5).land().lakes().rivers()
    m.area(WALK, "mapC").scalebar(500)
    m.save(__file__, "spread")
