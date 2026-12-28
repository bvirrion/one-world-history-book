"""Maps of chapter 36. Central Europe: Germany in its borders of 1937 (Cliopatria 1936) under the Poland of 1953, whose
western line is that of Potsdam; the dashed line is the Poland of 1938. North-east Asia: the lands under Japan in 1944."""
import re

from atlas import Map


def drop_specks(m, least=0.6):
    """Leave out the slivers of the last polity drawn (artefacts of the dataset): rings under `least` degrees both ways."""
    kind, tex = m.items[-1]
    head, body = tex.split("] ", 1)
    keep = []
    for ring in body.rstrip(";").split("\n  "):
        pts = [tuple(map(float, q)) for q in re.findall(r"\((-?[\d.]+),(-?[\d.]+)\)", ring)]
        xs, ys = zip(*pts)
        if max(xs) - min(xs) >= least or max(ys) - min(ys) >= least:
            keep.append(ring)
    m.items[-1] = (kind, head + "] " + "\n  ".join(keep) + ";")

if __name__ == "__main__":
    m = Map(5, 34, 44.6, 56.2, width=13.2).land().lakes().rivers(["Danube", "Elbe", "Vistula"])
    m.polity("Nazi Germany", 1936, "mapB", 0.4)
    drop_specks(m)
    m.polity("Republic of Poland", 1953, "mapE", 0.45)
    m.polity("Second Polish Republic", 1938, "mapA", 0.0, dashed=True)
    m.scalebar(200)
    m.save(__file__, "moves1945")
    m = Map(108, 151, 28, 55, width=12.4).land().lakes()
    m.polity("Empire of Japan", 1944, "mapB", 0.45)
    m.scalebar(500)
    m.save(__file__, "japan1945")
