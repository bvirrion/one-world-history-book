"""The United States after 1783, with the land north-west of the Ohio (ordinance of 1787)."""
from atlas import Map

NORTHWEST = [(-80.52, 40.64), (-80.7, 39.9), (-81.5, 39.35), (-82.2, 38.6), (-83.0, 38.73), (-84.5, 39.1), (-85.4, 38.7), (-85.75, 38.27),
             (-87.1, 37.8), (-88.0, 37.8), (-88.5, 37.1), (-89.15, 37.0), (-89.5, 37.3), (-89.9, 38.0), (-90.2, 38.7), (-91.4, 40.2),
             (-90.6, 41.5), (-91.1, 42.7), (-92.8, 44.7), (-93.2, 45.0), (-94.3, 46.3), (-95.2, 47.2), (-94.7, 49.0), (-93.0, 48.6),
             (-90.0, 48.1), (-88.4, 48.3), (-84.9, 46.9), (-84.3, 46.5), (-83.5, 46.0), (-82.5, 45.3), (-82.4, 43.0), (-83.1, 42.1),
             (-82.7, 41.7), (-80.52, 42.2), (-80.52, 40.64)]

if __name__ == "__main__":
    m = Map(-97, -60, 26, 50, width=13.2).land()
    for name, c in [("British Colonial Empire", "mapB"), ("Spanish Empire", "mapD"), ("United States of America", "mapA"),
                    ("Vermont Republic", "mapC")]:
        m.polity(name, 1784, c)
    m.area(NORTHWEST, "mapE")
    m.lakes().rivers(["Ohio", "Mississippi"])
    m.scalebar(500, corner="se")
    m.save(__file__, "us1787")
