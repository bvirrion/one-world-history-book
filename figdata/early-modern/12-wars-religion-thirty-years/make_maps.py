"""Central and western Europe in 1618 (Cliopatria) for the wars of religion; the smaller states of the Empire in one colour."""
from atlas import Map

STATES = (("Holy Roman Empire Minor States", "mapE"), ("Electorate of Brandenburg", "mapE"), ("Electorate of Saxony", "mapE"),
          ("Duchy of Bavaria", "mapE"), ("Electorate of Trier", "mapE"), ("Habsburg Monarchy", "mapA"), ("Iberian Union", "mapB"),
          ("Kingdom of France", "mapC"), ("Dutch Republic", "mapD"))

if __name__ == "__main__":
    m = Map(-3, 24, 43, 57, width=14.0).land().lakes().rivers(["Rhine", "Danube", "Elbe", "Seine", "Loire", "Rhone"])
    for name, colour in STATES:
        m.polity(name, 1618, colour)
    m.scalebar(200, "nw")
    m.save(__file__, "europe1618")
