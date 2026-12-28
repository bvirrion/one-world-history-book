"""Map of the chapter on the Church in medieval Europe: western Europe about 1200, with the lands of the Albigensian war."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10.5, 21, 36.5, 57.5, width=11.5).land().rivers(["Rhine", "Rhone", "Seine", "Danube"])
    m.area([(0.6, 43.0), (1.0, 44.4), (2.2, 44.6), (3.0, 44.0), (3.7, 43.7), (3.2, 43.0), (2.6, 42.7), (1.4, 42.7)], "mapC")
    m.scalebar(400)
    m.save(__file__, "church1200")
