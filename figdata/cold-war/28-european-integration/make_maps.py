"""Western Europe in 1986: the Six (A), the members of 1973 (B), of 1981 and 1986 (C), and EFTA in 1986 (E)."""
from atlas import Map

SIX = ["Federal Republic of Germany", "French Fifth Republic", "Republic of Italy", "Kingdom of Belgium", "Netherlands", "Luxembourg"]
NINE = ["Denmark", "Éire", "United Kingdom"]
TWELVE = ["Third Hellenic Republic", "Kingdom of Spain", "Portugal"]
EFTA = ["Kingdom of Norway", "Kingdom of Sweden", "Republic of Finland", "Swiss Confederation", "Second Republic of Austria"]

if __name__ == "__main__":
    m = Map(-11, 31, 35, 60.5, width=9.7).land()
    for names, colour in ((SIX, "mapB"), (NINE, "mapC"), (TWELVE, "mapE"), (EFTA, "mapH")):
        for n in names:
            m.polity(n, 1986, colour, 0.35 if colour == "mapH" else 0.6)
    m.save(__file__, "members1986")
