"""Chapter 15: the Levant about 800 BC; the western Mediterranean of the Phoenicians."""
from atlas import Map

if __name__ == "__main__":
    m = Map(32.6, 38.2, 29.8, 35.3, width=8.6).land()
    for name, col, op in (("Phoenicia", "omThm", 0.4), ("Kingdom of Israel", "omDef", 0.35), ("Kingdom of Judah", "omMeth", 0.4), ("Philistia", "ocYellow!75!white", 0.9)):
        m.polity(name, -800, col, op)
    m.lakes().line([(35.62, 33.2), (35.6, 32.9), (35.58, 32.7), (35.54, 32.3), (35.56, 32.0), (35.55, 31.76)], "blue!45!cyan!60!black, line width=0.5pt").scalebar(100, "se").save(__file__, "levant")
    Map(-11, 39, 27.5, 46, width=14.8).land().lakes().rivers(["Nile"]).scalebar(500, "sw").save(__file__, "west")
