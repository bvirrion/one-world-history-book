"""Maps of the chapter on the successor kingdoms and Charlemagne: the kingdoms about 600, the empire in 814."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 30, 35.5, 57.5, width=13).land().lakes().rivers(["Rhine", "Loire", "Seine", "Po", "Danube", "Rhone"])
    m.polity("Kingdom of the Franks", 600, "mapA").polity("Visigothic Kingdom", 600, "mapB")
    m.polity("Kingdom of the Lombards", 600, "mapC").polity("Eastern Roman Empire", 600, "mapD")
    m.polity("(Anglo-Saxon England)", 600, "mapE")
    m.scalebar(500)
    m.save(__file__, "kingdoms600")
    m = Map(-12, 30, 35.5, 57.5, width=13).land().lakes().rivers(["Rhine", "Loire", "Seine", "Elbe", "Po", "Danube", "Rhone"])
    m.polity("Kingdom of the Franks", 814, "mapA").polity("Emirate of Córdoba", 814, "mapB")
    m.polity("Byzantine Empire", 814, "mapD").polity("Papal States", 814, "mapE")
    m.polity("Duchy of Benevento", 814, "mapC").polity("Kingdom of Asturias", 814, "mapF")
    m.scalebar(500)
    m.save(__file__, "empire814")
