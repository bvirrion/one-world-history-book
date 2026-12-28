"""Africa in 1980: six countries compared in the chapter; crops, mines and railways are typed in the chapter."""
from atlas import Map

SIX = [("Republic of Botswana", "mapC"), ("Republic of Côte d'Ivoire", "mapA"), ("Ghana", "mapE"), ("Republic of Kenya", "mapF"),
       ("Zaire", "mapB"), ("Zambia", "mapG")]

if __name__ == "__main__":
    m = Map(-19, 53, -35.5, 24, width=12).land()
    for name, colour in SIX:
        m.polity(name, 1980, colour, 0.5)
    m.scalebar(1000).save(__file__, "africa1980")
