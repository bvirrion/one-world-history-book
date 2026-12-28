"""Chapter 8: Egypt, Syria and their neighbours in 1000, 1186 and 1300."""
from atlas import Map

YEARS = {1000: [("Fatimid Caliphate", "mapA"), ("Byzantine Empire", "mapB"), ("Buyid Dynasty", "mapD")],
         1186: [("Ayyubid Sultanate", "mapA"), ("Zengid Dynasty", "mapD"), ("Sultanate of Rum", "mapF"), ("Kingdom of Jerusalem", "mapE"),
                ("County of Tripoli", "mapE"), ("Principality of Antioch", "mapE"), ("Armenian Kingdom of Cilicia", "mapG")],
         1300: [("Mamluk Sultanate", "mapA"), ("Ilkhanate", "mapC"), ("Armenian Kingdom of Cilicia", "mapG")]}

if __name__ == "__main__":
    for year, states in YEARS.items():
        m = Map(24, 48, 21, 40, width=7.2).land()
        for name, colour in states:
            m.polity(name, year, colour, opacity=0.6)
        m.rivers(["Nile", "Euphrates", "Tigris"])
        m.scalebar(500, "sw")
        m.save(__file__, "east%d" % year)
