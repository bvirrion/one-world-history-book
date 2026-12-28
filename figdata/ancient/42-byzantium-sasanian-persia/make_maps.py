"""Maps of chapter 42: the two empires and their Arab allies, 555; the Persian advance, 624."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 66, 12, 50, width=15.4).land().lakes()
    m.polity("Eastern Roman Empire", 555, "mapB")
    m.polity("Sasanian Empire", 555, "mapD")
    m.polity("Ghassanids", 555, "mapC")
    m.polity("Lakhmid Kingdom", 555, "mapF")
    m.polity("Kingdom of Axum", 555, "mapE")
    m.scalebar(500)
    m.save(__file__, "two")
    m = Map(10, 60, 22, 48, width=15.4).land().lakes()
    m.polity("Sasanian Empire", 624, "mapD")
    m.polity("Eastern Roman Empire", 624, "mapB")
    m.polity("Avar Khaganate", 624, "mapG")
    m.scalebar(500)
    m.save(__file__, "war")
