"""Chapter 32: the seven states in 260 BC and the Qin empire in 210 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(98, 126, 24, 43, width=15).land()
    for name, col in (("Qin", "mapA"), ("Chu", "mapB"), ("Qi", "mapC"), ("Yan", "mapD"), ("Wei", "mapE"), ("Zhao", "mapE"), ("Han", "mapE")):
        m.polity(name, -260, col)
    m.lakes().rivers(["Yellow River", "Yangtze"]).scalebar(500, "se").save(__file__, "states")
    m = Map(98, 126.5, 20.5, 43.5, width=12).land().polity("Qin Dynasty", -210, "mapA").lakes().rivers(["Yellow River", "Yangtze"])
    # sketch: Sima Qian names only the two ends of the wall (Lintao, Liaodong) and of the road (Jiuyuan, Yunyang)
    m.line([(104.0, 34.4), (104.4, 36.4), (106.3, 38.4), (107.2, 40.9), (109.8, 41.3), (113, 41.2), (116.5, 41.9), (120, 42.2), (123, 41.9), (125.3, 40.6)], "omThm!80!black, line width=1.3pt")
    m.line([(109.9, 40.6), (108.6, 34.9)], "omDef!80!black, line width=1pt, dashed")
    m.scalebar(500, "se").save(__file__, "empire")
