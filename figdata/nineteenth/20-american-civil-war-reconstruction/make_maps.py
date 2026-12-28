"""Chapter 20 of Book 6: the states in 1861, and the ground of the campaigns of 1862-1865."""
from atlas import Map, polity

# State lines, simplified by hand from the boundaries fixed by law (parallels, meridians and rivers); the coast is cut from the country's outline.
MISS_33_35 = [(-91.17, 33.0), (-91.1, 33.8), (-90.6, 34.6), (-90.3, 35.0)]
SOUTH_35 = [(-85.6, 34.98), (-83.1, 35.0), (-82.3, 35.2), (-81.04, 35.15), (-80.8, 34.82), (-79.67, 34.8), (-78.55, 33.86), (-77.5, 33.0)]
OHIO_VA = [(-82.6, 38.42), (-82.2, 38.6), (-81.75, 39.0), (-81.7, 39.25), (-80.87, 39.7), (-80.6, 40.6), (-80.52, 40.64)]
TUG = [(-83.68, 36.6), (-82.9, 36.95), (-81.97, 37.54), (-82.6, 38.17), (-82.6, 38.42)]
POTOMAC = [(-79.48, 39.2), (-78.8, 39.6), (-78.2, 39.67), (-77.8, 39.35), (-77.3, 39.05), (-77.05, 38.85), (-77.2, 38.4), (-76.9, 38.28),
           (-76.3, 37.95), (-75.9, 37.95), (-75.24, 38.03)]
BOOTHEEL = [(-90.15, 36.5), (-90.37, 36.0), (-89.7, 36.0), (-89.5, 36.5)]
FIRST_SEVEN = ([(-107.0, 31.8), (-103.06, 32.0), (-103.04, 36.5), (-100.0, 36.5), (-100.0, 34.56), (-98.1, 34.1), (-96.9, 33.9), (-95.5, 33.9),
                (-94.04, 33.55), (-94.04, 33.0)] + MISS_33_35 + SOUTH_35
               + [(-78.0, 31.0), (-79.5, 28.0), (-79.5, 24.3), (-83.0, 24.3), (-85.0, 28.0), (-88.0, 28.8), (-89.0, 28.4), (-94.0, 28.8),
                  (-96.5, 27.0), (-96.8, 25.6), (-98.5, 25.4), (-101.5, 26.5), (-103.0, 28.3), (-105.0, 29.5), (-107.0, 31.0)])
NEXT_FOUR = ([(-94.04, 33.0), (-94.04, 33.55), (-94.45, 33.64), (-94.43, 35.4), (-94.62, 36.5)] + BOOTHEEL + [(-88.07, 36.5), (-88.07, 36.68)]
             + TUG + OHIO_VA[1:] + [(-80.52, 39.72), (-79.48, 39.72)] + POTOMAC + [(-74.0, 37.0), (-74.6, 34.8)] + SOUTH_35[::-1]
             + MISS_33_35[::-1])
MISSOURI = ([(-94.62, 36.5), (-94.62, 39.1), (-95.3, 40.0), (-95.77, 40.58), (-91.73, 40.61), (-91.4, 40.4), (-91.5, 40.0), (-90.7, 39.0),
             (-90.15, 38.8), (-90.2, 38.2), (-89.5, 37.3), (-89.1, 37.0)] + BOOTHEEL[::-1])
KENTUCKY = ([(-89.5, 36.5), (-89.1, 37.0), (-88.5, 37.1), (-88.05, 37.8), (-87.1, 37.8), (-86.5, 38.0), (-85.8, 38.28), (-85.4, 38.7),
             (-84.82, 39.1), (-84.3, 38.95), (-83.7, 38.65), (-82.9, 38.75)] + TUG[::-1] + [(-88.07, 36.68), (-88.07, 36.5)])
MARYLAND_DELAWARE = [(-79.48, 39.72), (-75.79, 39.72), (-75.5, 39.83), (-75.4, 39.7), (-75.55, 39.45), (-75.1, 38.9), (-74.5, 38.7)] + POTOMAC[::-1]
WEST_VIRGINIA = [(-81.97, 37.54), (-81.7, 37.2), (-80.3, 37.5), (-79.3, 38.4), (-78.35, 39.4), (-77.83, 39.13), (-77.72, 39.32)]
GROUPS = {"seven": [FIRST_SEVEN], "four": [NEXT_FOUR], "border": [MISSOURI, KENTUCKY, MARYLAND_DELAWARE]}
STYLE = {"seven": ("omThm", 0.55), "four": ("omThm", 0.25), "border": ("mapC", 0.6)}


def inside(point, ring):
    """Ray casting: is the point inside the ring?"""
    x, y = point
    hit = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def draw_groups(m):
    """The three groups, cut at the coast by the country's own outline, over its tint."""
    rings = [q for poly in polity("United States of America", 1900) for q in m._ringpaths(poly)]
    out = ["\\begin{scope}", "\\clip %s;" % "\n  ".join(rings)]
    for key, areas in GROUPS.items():
        color, tint = STYLE[key]
        for points in areas:
            path = " -- ".join(m._p(p) for p in points) + " -- cycle"
            out.append("\\fill[white] %s;\n\\filldraw[fill=%s, fill opacity=%.2f, draw=%s!80!black, line width=0.45pt] %s;"
                       % (path, color, tint, color, path))
    out.append("\\end{scope}")
    m.items.append(("polity", "\n".join(out)))


if __name__ == "__main__":
    m = Map(-107, -66, 24, 48.5, width=14.0).land().lakes()
    m.polity("United States of America", 1900, "mapA", opacity=0.45)
    draw_groups(m)
    m.line(WEST_VIRGINIA, "black!70, line width=0.6pt, dash pattern=on 2pt off 1.4pt").scalebar(500, "se")
    m.save(__file__, "states-1861")
    c = Map(-93, -74.5, 29.2, 41.0, width=13.4).land().lakes()
    c.rivers(["Mississippi", "Ohio"]).scalebar(200, "se")
    c.save(__file__, "campaigns")
