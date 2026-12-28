"""Chapter 7: the western lands of Islam in 1000, 1100 and 1250."""
from atlas import Map

YEARS = {1000: [("Caliphate of Córdoba", "mapA"), ("Fatimid Caliphate", "mapC"), ("Kingdom of León", "mapB"), ("Barghawata Conference", "mapD")],
         1100: [("Almoravid Dynasty", "mapA"), ("Taifa of Zaragoza", "mapD"), ("Kingdom of Castile", "mapB"), ("Kingdom of Aragon", "mapE")],
         1250: [("Emirate of Granada", "mapA"), ("Marinid Sultanate", "mapC"), ("Zayyanid Dynasty", "mapD"), ("Hafsid Dynasty", "mapF"),
                ("Crown of Castile", "mapB"), ("Kingdom of Portugal", "mapE"), ("Crown of Aragon", "mapG")]}

if __name__ == "__main__":
    for year, states in YEARS.items():
        m = Map(-14, 12, 28, 45, width=7.2).land()
        for name, colour in states:
            m.polity(name, year, colour, opacity=0.6)
        m.scalebar(500, "sw")
        m.save(__file__, "west%d" % year)
