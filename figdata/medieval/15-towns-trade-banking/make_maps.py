"""Map of the chapter on towns and trade: coast and rivers from the Atlantic to Novgorod, for the trade routes about 1300."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 33, 35.4, 61.6, width=11.6).land().lakes().rivers(["Rhine", "Seine", "Elbe", "Rhone", "Po", "Danube", "Vistula", "Loire"])
    m.scalebar(500)
    m.save(__file__, "trade1300")
