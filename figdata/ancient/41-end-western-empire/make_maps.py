"""Maps of chapter 41: the two halves of the empire, 395; the West in 470."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 45, 27, 58, width=15.4).land().lakes()
    m.polity("Western Roman Empire", 395, "mapA")
    m.polity("Eastern Roman Empire", 395, "mapB")
    m.polity("Sasanian Empire", 395, "mapD")
    m.scalebar(500)
    m.save(__file__, "halves")
    m = Map(-12, 38, 29, 57, width=15.4).land().lakes()
    m.polity("Eastern Roman Empire", 470, "mapB")
    m.polity("Visigothic Kingdom", 470, "mapC")
    m.polity("Vandal Kingdom", 470, "mapE")
    m.polity("Burgundian Kingdom", 470, "mapD")
    m.polity("Kingdom of the Suebi", 470, "mapG")
    m.polity("Western Roman Empire", 470, "mapA")
    m.polity("Kingdom of the Franks", 470, "mapF")
    m.scalebar(500)
    m.save(__file__, "west")
