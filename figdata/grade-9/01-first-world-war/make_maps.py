"""Chapter 48 of Book 1: the two camps of the First World War on the borders of 1914 (Cliopatria), with the western front (schematic)."""
from atlas import Map

FRONT = [(2.74, 51.14), (3.0, 50.8), (2.8, 50.3), (3.1, 49.8), (3.6, 49.4), (4.8, 49.21), (5.5, 49.1), (6.3, 48.8), (6.95, 48.45), (7.1, 47.5)]

if __name__ == "__main__":
    m = Map(-11, 47, 30, 61, width=13.4).land().lakes()
    for name in ("German Empire", "Austria-Hungary", "Ottoman Empire", "Kingdom of Bulgaria"):
        m.polity(name, 1914, "mapB")
    for name in ("United Kingdom", "French Third Republic", "Russian Empire", "Kingdom of Belgium", "Kingdom of Serbia", "Kingdom of Montenegro"):
        m.polity(name, 1914, "mapA")
    for name in ("Kingdom of Italy", "Kingdom of Romania", "Kingdom of Greece", "Portuguese Republic"):
        m.polity(name, 1914, "mapA", opacity=0.2)
    m.line(FRONT, "black, line width=1.4pt")
    m.scalebar(500)
    m.save(__file__, "europe1914")
