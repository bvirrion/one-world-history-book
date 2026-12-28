"""Southeast Asia in 1620; the two Vietnamese lordships and the move south, 1650."""
from atlas import Map

if __name__ == "__main__":
    m = Map(91.5, 128, -10.8, 27.2, width=12.2).land().lakes().rivers()
    for name, c in [("Toungoo Dynasty", "mapA"), ("Ayutthaya Kingdom", "mapB"), ("Lan Xang", "mapC"),
                    ("Cambodia", "mapD"), ("Trịnh lords", "mapE"), ("Nguyễn lords", "mapC"),
                    ("Sultanate of Aceh", "mapA"), ("Mataram Sultanate", "mapB")]:
        try:
            m.polity(name, 1620, c)
        except Exception as e:
            print("MISSING", name, e)
    m.scalebar(500, corner="se")
    m.save(__file__, "sea1620")

    m = Map(101.8, 110.6, 8.2, 22.8, width=7.2).land().lakes().rivers()
    for name, c in [("Trịnh lords", "mapE"), ("Nguyễn lords", "mapC")]:
        m.polity(name, 1620, c)
    m.scalebar(200, corner="se")
    m.save(__file__, "vietnam")
