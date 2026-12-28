"""South America in 1932 with the disputed Chaco, and Mexico with the states of the Cristero war and the oil coast."""
from atlas import Map

# Chaco Boreal between the Paraguay, the Pilcomayo and the foot of the Andes; schematic outline
CHACO = [(-57.7, -25.2), (-58.6, -24.9), (-59.6, -24.3), (-60.8, -23.8), (-62.6, -22.3), (-62.9, -21.3), (-62.2, -20.4),
         (-60.6, -19.4), (-59.1, -19.3), (-58.2, -19.8), (-57.9, -20.6), (-57.95, -22.0), (-57.1, -23.4), (-57.5, -24.5)]
OIL = [(-98.3, 22.6), (-97.9, 21.6), (-97.3, 20.6), (-96.4, 19.4), (-95.2, 18.6), (-94.2, 18.1), (-94.4, 17.3), (-95.6, 17.7),
       (-96.9, 18.7), (-97.8, 20.1), (-98.6, 21.4), (-98.9, 22.5)]
CRISTERO = [(-105.2, 22.4), (-104.6, 23.4), (-103.2, 23.4), (-101.9, 22.6), (-101.2, 21.6), (-100.8, 20.6), (-100.6, 19.8),
            (-101.3, 18.7), (-102.6, 18.2), (-103.8, 18.9), (-105.2, 19.8), (-105.4, 20.9)]


def south_america():
    m = Map(-82, -34, -42.5, 13, width=8.0).land().lakes()
    for name, col, o in (("Unitary State of Brazil", "ocMint", 0.30), ("Argentine Republic", "ocBlue", 0.30), ("Bolivia", "ocRed", 0.30), ("Paraguay", "ocYellow", 0.60)):
        m.polity(name, 1932, col, opacity=o)
    m.area(CHACO, "ocInk")
    m.scalebar(1000, corner="se")
    m.save(__file__, "south_america")


def mexico():
    m = Map(-117, -86, 14, 32.5, width=10.8).land().lakes()
    m.polity("Mexico", 1930, "ocYellow", opacity=0.35)
    m.area(CRISTERO, "ocRed")
    m.area(OIL, "ocBlue")
    m.scalebar(500, corner="sw")
    m.save(__file__, "mexico")


if __name__ == "__main__":
    south_america()
    mexico()
