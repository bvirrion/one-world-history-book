"""Chapter 19 of Book 6: the growth of the United States 1790-1853; the removal of the south-eastern nations."""
from atlas import Map

DASH = "black!75, line width=0.7pt, dash pattern=on 2.5pt off 1.5pt"
# Drawn from the texts of the treaties (1783, 1803, 1819, 1846, 1848, 1853), along rivers and parallels: approximate.
MISSISSIPPI = [(-89.6, 30.2), (-91.2, 30.3), (-91.6, 31.0), (-91.0, 32.5), (-91.1, 33.8), (-90.0, 35.1), (-89.4, 36.6), (-90.2, 38.7),
               (-91.4, 40.2), (-90.2, 41.8), (-91.2, 43.5), (-93.0, 44.9), (-94.4, 46.2), (-95.2, 47.3), (-95.1, 49.2)]
TREATY_1819 = [(-93.8, 29.7), (-93.6, 31.0), (-94.05, 32.0), (-94.05, 33.6), (-96.5, 33.8), (-98.5, 34.1), (-100.0, 34.55), (-100.0, 37.75),
               (-102.5, 38.05), (-104.6, 38.25), (-106.3, 39.1), (-106.4, 42.0), (-124.2, 42.0)]
DIVIDE = [(-106.4, 42.0), (-108.6, 42.5), (-109.8, 43.5), (-111.0, 44.6), (-113.4, 44.6), (-114.0, 45.6), (-112.8, 46.6), (-113.6, 49.0)]
FLORIDA = [(-91.6, 31.0), (-87.6, 31.0), (-85.0, 31.0), (-84.8, 30.7), (-82.1, 30.4), (-81.45, 30.7)]
TEXAS = [(-106.5, 31.8), (-107.0, 33.5), (-106.6, 35.6), (-106.3, 37.6), (-106.3, 39.1)]
GADSDEN = [(-114.7, 32.7), (-112.5, 33.2), (-110.0, 33.05), (-108.6, 32.8), (-107.2, 32.6), (-106.5, 31.8)]

if __name__ == "__main__":
    m = Map(-126, -65, 23.5, 50.5, width=14.4).land().lakes()
    m.polity("United States of America", 1900, "mapA", opacity=0.45)
    m.rivers(["Mississippi", "Rio Grande", "Ohio"])
    for line in (MISSISSIPPI, TREATY_1819, DIVIDE, FLORIDA, TEXAS, GADSDEN):
        m.line(line, DASH)
    m.scalebar(1000)
    m.save(__file__, "growth-1790-1853")
    v = Map(-98, -79, 27.5, 38.6, width=12.6).land().lakes().rivers(["Mississippi", "Ohio", "Red River"])
    v.scalebar(300, "sw")
    v.save(__file__, "removal-1830s")
