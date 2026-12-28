"""The grass belt with tombs and sites; the Xiongnu and the Han about 160 BC."""
from atlas import Map

if __name__ == "__main__":
    b = Map(20, 125, 28, 60, width=13.6).land().lakes()
    b.area([(28, 47), (36, 50), (48, 52), (60, 53), (72, 53), (80, 51), (84, 48), (90, 45), (98, 46), (106, 49), (116, 50), (121, 47),
            (117, 43), (108, 42), (100, 42.5), (90, 43), (82, 44.5), (74, 47), (62, 47.5), (50, 47), (42, 46), (34, 46.2)], "mapC")
    b.scalebar(1000).save(__file__, "belt")
    x = Map(74, 130, 27, 56, width=13.6).land().lakes().rivers()
    x.polity("Han Dynasty", -160, "mapB").polity("Xiongnu", -160, "mapC", opacity=0.3, dashed=True)
    x.scalebar(500).save(__file__, "xiongnu")
