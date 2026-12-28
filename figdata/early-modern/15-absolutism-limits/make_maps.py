"""Western and central Europe in 1700 (Cliopatria): France, Spain, the Habsburg Monarchy, Brandenburg-Prussia, the Dutch Republic."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 24, 36, 57, width=12.6).land().lakes().rivers(["Rhine", "Danube", "Elbe", "Seine", "Loire", "Rhone", "Vistula"])
    for name, colour in [("Kingdom of France", "mapA"), ("Kingdom of Spain", "mapE"), ("Habsburg Monarchy", "mapC"),
                         ("Brandenburg-Prussia", "mapB"), ("Dutch Republic", "mapD")]:
        m.polity(name, 1700, colour)
    m.scalebar(400, "nw")
    m.save(__file__, "europe1700")
