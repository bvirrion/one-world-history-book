"""Kush on the Nile; Africa with Nok, early furnaces, the forest and two routes of the Bantu languages."""
from atlas import Map

if __name__ == "__main__":
    k = Map(24, 42, 14, 32, width=8.6).land().lakes().rivers()
    k.area([(32.9, 24.0), (33.6, 22.6), (32.4, 21.0), (31.4, 19.8), (33.0, 19.8), (34.8, 18.4), (35.2, 16.6), (33.9, 15.4), (32.2, 15.6),
            (31.6, 17.2), (30.0, 18.4), (29.7, 20.2), (30.9, 21.8), (31.8, 23.4)], "mapA")
    k.scalebar(500).save(__file__, "kush")
    a = Map(-20, 52, -36, 24, width=11.0).land().lakes().rivers()
    a.area([(9.2, 4.2), (13, 3.8), (18, 4.2), (24, 3.4), (29.3, 2.2), (28.8, -1.8), (25, -4.2), (20, -4.6), (15.5, -3.8), (11.5, -3.4), (9.2, -0.5)], "mapC")
    a.scalebar(1000).save(__file__, "africa")
