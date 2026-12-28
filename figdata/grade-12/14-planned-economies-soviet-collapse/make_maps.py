"""Europe and western Asia at the end of 1991: the states that came out of the Soviet Union (atlas rows of 1992; Lithuania 1991), its
six former allies, and the two republics that had left Yugoslavia."""
from atlas import Map, polity

NEW = ["Russian Federation", "Chechen Republic", "Ukraine", "Republic of Belarus", "Republic of Moldova", "Republic of Armenia",
       "Republic of Azerbaijan", "Kazakhstan", "Republic of Uzbekistan", "Turkmenistan", "Republic of Latvia", "Republic of Estonia", "Georgia"]
OUTLINE = "\\draw[black!75, line width=0.7pt, dashed] %s;"

if __name__ == "__main__":
    m = Map(5, 62, 36, 62, width=13.2).land()
    for s in NEW:
        m.polity(s, 1992, "mapA", 0.5)
    m.polity("Republic of Lithuania", 1991, "mapA", 0.5)
    for poly in polity("Russian-occupied territories", 1992):   # drawn with Moldova and Georgia, as in 1991
        rings = m._ringpaths(poly)
        if rings:
            m.items.append(("polity", "\\fill[fill=mapA, fill opacity=0.5] %s;" % " ".join(rings)))
    for s in ("Republic of Poland", "Hungary", "Republic of Bulgaria", "Romania"):
        m.polity(s, 1991, "mapB", 0.5)
    m.polity("Czechoslovakia", 1968, "mapB", 0.5)
    m.polity("Federated Republic of Germany", 1991, "mapC", 0.35)
    m.polity("German Democratic Republic", 1989, "mapB", 0.5)
    m.polity("Socialist Federal Republic of Yugoslavia", 1991, "mapH", 0.35)
    for s in ("Republic of Slovenia", "Republic of Croatia"):
        m.polity(s, 1992, "mapD", 0.5)
    m.scalebar(500).save(__file__, "europe1991")
