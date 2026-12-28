"""Maps of chapter 1: the two alliances in 1914-1918 on the borders of 1914 (Cliopatria), and the Western Front of 1918.
The front lines follow maps 9 and 10 of Ayres, The War with Germany (1919), and, for the British sector on 11 November 1918,
the list of places in Haig's despatches (p. 298). East of Metz the line is schematic."""
from atlas import Map, polity

MARCH = [(2.74, 51.14), (2.87, 51.02), (2.98, 50.93), (3.03, 50.88), (3.0, 50.78), (2.95, 50.69), (2.78, 50.53), (2.82, 50.42), (2.86, 50.28),
         (3.02, 50.18), (3.12, 50.08), (3.2, 49.95), (3.25, 49.84), (3.34, 49.66), (3.38, 49.53), (3.6, 49.46), (3.85, 49.41), (4.0, 49.33)]
JULY = [(2.74, 51.14), (2.86, 51.02), (2.92, 50.9), (2.88, 50.82), (2.74, 50.77), (2.62, 50.72), (2.59, 50.62), (2.7, 50.55), (2.82, 50.42),
        (2.84, 50.28), (2.72, 50.15), (2.62, 50.0), (2.49, 49.87), (2.44, 49.75), (2.49, 49.63), (2.75, 49.54), (2.95, 49.46), (3.15, 49.38),
        (3.2, 49.2), (3.28, 49.08), (3.4, 49.04), (3.65, 49.06), (3.85, 49.12), (3.95, 49.2), (4.0, 49.33)]
COMMON = [(4.0, 49.33), (4.12, 49.26), (4.35, 49.2), (4.8, 49.21), (5.1, 49.22), (5.38, 49.26), (5.55, 49.2), (5.6, 49.05), (5.52, 48.88),
          (5.8, 48.87), (6.05, 48.93), (6.3, 48.8), (6.6, 48.62), (6.95, 48.45), (7.05, 48.15), (7.1, 47.85), (7.1, 47.5)]
NOVEMBER = [(3.75, 51.27), (3.78, 51.05), (3.85, 50.87), (3.88, 50.77), (3.83, 50.71), (3.88, 50.65), (3.95, 50.53), (4.02, 50.45), (4.12, 50.31),
            (4.18, 50.17), (4.3, 50.0), (4.5, 49.92), (4.72, 49.78), (4.94, 49.70), (5.15, 49.6), (5.25, 49.49), (5.45, 49.35), (5.65, 49.2),
            (5.85, 49.05), (6.05, 48.93)]


def belgian_land_border():
    """The ring of Belgium without its coast, which the detailed coastline already gives."""
    ring = max((r for poly in polity("Kingdom of Belgium", 1914) for r in poly), key=len)[:-1]
    coast = [i for i, (x, y) in enumerate(ring) if x < 3.42 and y > 51.02]
    k = coast[0] if coast else 0
    turned = ring[k:] + ring[:k]
    return [p for p in turned if not (p[0] < 3.42 and p[1] > 51.02)]


if __name__ == "__main__":
    m = Map(-10, 45, 35, 62, width=11.4).land().lakes()
    for name in ("German Empire", "Austria-Hungary", "Ottoman Empire", "Kingdom of Bulgaria"):
        m.polity(name, 1914, "mapB")
    for name in ("United Kingdom", "French Third Republic", "Russian Empire", "Kingdom of Belgium", "Kingdom of Serbia", "Kingdom of Montenegro"):
        m.polity(name, 1914, "mapA")
    for name in ("Kingdom of Italy", "Kingdom of Romania", "Kingdom of Greece", "Portuguese Republic"):
        m.polity(name, 1914, "mapA", opacity=0.2)
    m.scalebar(500)
    m.save(__file__, "europe1914")
    m = Map(1.3, 8.3, 47.4, 51.5, width=12).land()
    m.polity("German Empire", 1914, "mapB", opacity=0.25)
    m.line(belgian_land_border(), "black!45, line width=0.5pt")
    m.line(MARCH + COMMON[1:], "omDef, line width=1.6pt")
    m.line(JULY, "omThm, line width=1.6pt, densely dashed")
    m.line(NOVEMBER, "black, line width=1.6pt, dotted")
    m.scalebar(50)
    m.save(__file__, "westfront")
