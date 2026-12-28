"""Maps of chapter 43: Aksum and Himyar about 350; Aksum with South Arabia, 540."""
from atlas import Map

if __name__ == "__main__":
    m = Map(26, 62, 5, 33, width=14.2).land().lakes()
    m.polity("Roman Empire", 350, "mapB")
    m.polity("Sasanian Empire", 350, "mapD")
    m.polity("Himyarite Kingdom", 350, "mapC")
    m.polity("Kingdom of Axum", 350, "mapE")
    m.scalebar(500)
    m.save(__file__, "two")
    m = Map(35, 55, 9, 20, width=13.5).land().lakes()
    m.polity("Kingdom of Axum", 540, "mapE")
    m.scalebar(200)
    m.save(__file__, "kaleb")
