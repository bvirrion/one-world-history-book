"""Chapter 16: the three beginnings of coinage; the hatched zones are the author's sketch."""
from atlas import Map

if __name__ == "__main__":
    m = Map(12, 125, 12, 47, width=14.8).land().lakes()
    m.area([(20, 36), (20, 41.5), (30, 41.3), (31, 39.5), (30, 36), (24, 34.8)], "omThm!45")
    m.area([(69, 35.6), (74.5, 35), (78, 30.5), (86, 27), (88, 24.5), (84, 23.5), (76, 24), (72, 29), (69, 32.5)], "omDef!45")
    m.area([(108, 36.5), (112, 39), (118, 41), (120, 37.5), (118, 34), (114, 32.5), (109, 33.8)], "omMeth!45")
    m.scalebar(1000, "sw").save(__file__, "world")
