"""Map of chapter 3: the blocs at the end of 1917 on the borders of 1914 (Cliopatria), the blockade and the fronts (schematic)."""
from atlas import Map

WEST = [(2.74, 51.14), (2.95, 50.69), (2.86, 50.28), (3.25, 49.84), (3.4, 49.5), (4.12, 49.26), (5.38, 49.26), (5.6, 49.05), (6.3, 48.8), (6.95, 48.45), (7.1, 47.5)]
ITALY = [(10.5, 46.55), (10.8, 45.85), (11.7, 45.9), (12.2, 45.8), (12.75, 45.52)]
EAST = [(24.4, 57.2), (25.6, 56.6), (26.5, 55.9), (26.4, 54.5), (26.0, 53.1), (26.1, 52.1), (25.3, 51.0), (25.7, 49.6), (26.2, 48.3), (26.6, 46.6), (27.2, 45.7), (28.2, 45.3), (29.7, 45.1)]
MACEDONIA = [(19.4, 40.6), (20.7, 40.9), (21.6, 41.1), (22.7, 41.15), (23.85, 40.75)]

if __name__ == "__main__":
    m = Map(-12, 45, 35, 65, width=10.6).land().lakes()
    for name in ("German Empire", "Austria-Hungary", "Ottoman Empire", "Kingdom of Bulgaria"):
        m.polity(name, 1914, "mapB")
    for name in ("United Kingdom", "French Third Republic", "Russian Empire", "Kingdom of Belgium", "Kingdom of Serbia", "Kingdom of Montenegro",
                 "Kingdom of Italy", "Kingdom of Romania", "Kingdom of Greece", "Portuguese Republic"):
        m.polity(name, 1914, "mapA", opacity=0.55)
    for front in (WEST, ITALY, EAST, MACEDONIA):
        m.line(front, "black, line width=1.5pt")
    m.line([(-3.0, 58.9), (0, 60.3), (4.8, 61.2)], "omThm, line width=2pt, densely dashed")
    m.line([(1.25, 51.35), (1.95, 50.65)], "omThm, line width=2.4pt")
    m.scalebar(500)
    m.save(__file__, "blocs1917")
