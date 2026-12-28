"""Chapter 9: the Byzantine Empire and its neighbours in 780 and in 1025."""
from atlas import Map

YEARS = {780: [("Byzantine Empire", "mapB"), ("First Bulgarian Empire", "mapD"), ("Abbasid Caliphate", "mapA")],
         1025: [("Byzantine Empire", "mapB"), ("Fatimid Caliphate", "mapA")]}

if __name__ == "__main__":
    for year, states in YEARS.items():
        m = Map(10, 46, 33.5, 46.5, width=11.6).land()
        for name, colour in states:
            m.polity(name, year, colour, opacity=0.6)
        m.rivers(["Danube", "Euphrates", "Tigris"])
        m.scalebar(500, "sw")
        m.save(__file__, "empire%d" % year)
