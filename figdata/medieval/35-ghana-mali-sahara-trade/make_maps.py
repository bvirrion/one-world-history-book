"""Chapter 35: Ghana (1050), Mali (1350) and the roads across the Sahara."""
from atlas import Map

ROADS = [
    [(-4.28, 31.28), (-5.0, 23.6), (-7.03, 17.3), (-7.97, 15.77)],            # Sijilmasa, Taghaza, Walata, Kumbi Saleh
    [(-4.28, 31.28), (-8.5, 27.5), (-10.41, 17.42), (-7.97, 15.77)],          # the western road to Awdaghust
    [(5.33, 31.95), (1.2, 18.8), (-0.04, 16.27)],                             # Wargla, Tadmekka, Gao
    [(9.5, 30.13), (6.0, 24.0), (1.2, 18.8)],                                 # Ghadames, Tadmekka
    [(-0.04, 16.27), (6.6, 17.4), (-0.2, 27.0), (-4.28, 31.28)],              # Gao, Takedda, Tuat, Sijilmasa
]

if __name__ == "__main__":
    m = Map(-19, 17, 8, 34, width=11.2).land()
    m.polity("Mali Empire", 1350, "mapB", opacity=0.4)
    m.polity("Ghana Empire", 1050, "mapA", opacity=0.65)
    m.lakes()
    m.rivers(["Niger"])
    m.area([(-12.4, 12.6), (-11.2, 12.6), (-11.2, 14.2), (-12.2, 14.4)], "mapC")
    m.area([(-10.6, 11.0), (-9.0, 11.0), (-8.8, 12.0), (-10.2, 12.3)], "mapC")
    for road in ROADS:
        m.line(road, "black!75, dashed, line width=0.6pt")
    m.scalebar(500, "sw")
    m.save(__file__, "west_africa")
