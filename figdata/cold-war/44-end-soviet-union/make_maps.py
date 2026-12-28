"""The fifteen states at the end of 1991 (atlas rows dated 1992; Lithuania 1991): Russia, the ten other members of the
Commonwealth of 21 December 1991, and the four republics outside it (places read from an atlas)."""
from atlas import Map, polity

MEMBERS = ["Ukraine", "Republic of Belarus", "Republic of Moldova", "Republic of Armenia", "Republic of Azerbaijan", "Kazakhstan",
           "Republic of Uzbekistan", "Turkmenistan", "Kyrgyzstan", "Republic of Tajikistan"]

if __name__ == "__main__":
    m = Map(18, 92, 36, 64, width=13.5).land()
    # Chechnya, a region of Russia that had declared itself independent, is drawn with Russia
    for s in ("Russian Federation", "Chechen Republic"):
        m.polity(s, 1992, "mapA", 0.45)
    for s in MEMBERS:
        m.polity(s, 1992, "mapB", 0.4)
    m.polity("Republic of Lithuania", 1991, "mapE", 0.55)
    for s in ("Republic of Latvia", "Republic of Estonia", "Georgia"):
        m.polity(s, 1992, "mapE", 0.55)
    # the atlas draws parts of Moldova and Georgia apart from 1992: they are given back to the republic of 1991
    for poly in polity("Russian-occupied territories", 1992):
        x = sum(p[0] for p in poly[0]) / len(poly[0])
        color, op = ("mapB", 0.4) if x < 35 else ("mapE", 0.55)
        rings = m._ringpaths(poly)
        if rings:  # one of the pieces is too small to be drawn
            m.items.append(("polity", "\\fill[fill=%s, fill opacity=%.2f] %s;" % (color, op, " ".join(rings))))
    m.scalebar(1000).save(__file__, "states")
