"""Maps of the chapter on the crusades: the march of 1096-1099, and the Latin states in 1100, 1144 and 1190."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-3, 43, 29, 53.6, width=11.8).land().lakes().rivers(["Rhine", "Danube", "Seine", "Rhone", "Po", "Euphrates", "Tigris", "Nile"])
    m.scalebar(500)
    m.save(__file__, "march")
    states = [("Fatimid Caliphate", "mapB"), ("Kingdom of Jerusalem", "mapA"), ("County of Edessa", "mapA"),
              ("Principality of Antioch", "mapA"), ("Armenian Kingdom of Cilicia", "mapE"), ("Byzantine Empire", "mapC")]
    win = (31.5, 42.5, 28.8, 38.8)
    later = {1100: [("Great Seljuk Empire", "mapD"), ("Sultanate of Rum", "mapF")],
             1144: [("Great Seljuk Empire", "mapD"), ("Zengid Dynasty", "mapF"), ("County of Tripoli", "mapA")]}
    for year in (1100, 1144):
        m = Map(*win, width=5.25).land().lakes().rivers(["Euphrates"])
        for name, colour in later[year] + states:
            m.polity(name, year, colour)
        m.scalebar(200)
        m.save(__file__, f"levant{year}")
    m = Map(*win, width=5.25).land().lakes().rivers(["Euphrates"])
    for name, colour in [("Ayyubid Sultanate", "mapB"), ("Zengid Dynasty", "mapF"), ("Kingdom of Jerusalem", "mapA"),
                         ("Principality of Antioch", "mapA"), ("County of Tripoli", "mapA"), ("Armenian Kingdom of Cilicia", "mapE")]:
        m.polity(name, 1190, colour)
    m.scalebar(200)
    m.save(__file__, "levant1190")
