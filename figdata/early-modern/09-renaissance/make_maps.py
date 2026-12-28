"""Italy in 1494, on the eve of the French invasion (Cliopatria), for the chapter on the Renaissance."""
from atlas import Map

if __name__ == "__main__":
    m = Map(6.4, 19.0, 37.0, 46.9, width=10.5).land().lakes().rivers(["Po"])
    for name, colour in (("Republic of Venice", "mapB"), ("Duchy of Milan", "mapD"), ("Republic of Florence", "mapA"),
                         ("Papal States", "mapE"), ("Kingdom of Naples", "mapC")):
        m.polity(name, 1494, colour)
    m.scalebar(200)
    m.save(__file__, "italy1494")
