"""Maps of chapter 40: the empire in three parts, 269; the empire of the four rulers, 300."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 60, 22, 57, width=15.4).land().lakes()
    m.polity("Roman Empire", 269, "mapA")
    m.polity("Gallic Empire", 269, "mapB")
    m.polity("Palmyrene Empire", 269, "mapE")
    m.polity("Sasanian Empire", 269, "mapD")
    m.scalebar(500)
    m.save(__file__, "three")
    m = Map(-11, 50, 22, 57, width=15.4).land().lakes()
    m.polity("Roman Empire", 300, "mapA")
    m.scalebar(500)
    m.save(__file__, "four")
