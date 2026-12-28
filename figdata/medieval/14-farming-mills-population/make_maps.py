"""Map of the chapter on farming and mills: north-western Europe, with new farmland and the places of the famine."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-6, 20.5, 48.4, 56.4, width=12.5).land().rivers(["Rhine", "Elbe", "Seine", "Vistula"])
    m.area([(4.25, 52.0), (4.6, 51.85), (5.1, 51.95), (5.25, 52.3), (4.95, 52.7), (4.7, 52.9)], "mapC")
    m.area([(10.0, 53.7), (10.3, 54.2), (11.2, 54.1), (12.2, 54.1), (14.0, 53.9), (15.2, 53.6), (15.6, 52.4), (17.6, 51.6),
            (18.0, 50.6), (16.8, 50.4), (15.0, 50.9), (13.0, 50.8), (12.1, 51.6), (11.9, 52.8), (11.0, 53.3)], "mapB")
    m.scalebar(200)
    m.save(__file__, "newland")
