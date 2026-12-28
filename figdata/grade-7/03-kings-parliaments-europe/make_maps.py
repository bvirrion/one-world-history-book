"""Western Europe in 1700."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 27, 36, 59.5, width=13.0).land().lakes().rivers(["Rhine", "Danube", "Seine", "Loire"])
    for name, colour in [("Kingdom of France", "mapA"), ("Kingdom of England", "mapB"), ("Kingdom of Spain", "mapE"),
                         ("Dutch Republic", "mapD"), ("Polish-Lithuanian Commonwealth", "mapC")]:
        m.polity(name, 1700, colour)
    m.scalebar(400, "sw")
    m.save(__file__, "europe1700")
