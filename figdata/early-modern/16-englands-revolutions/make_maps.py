"""The three kingdoms of the Stuarts, 1637-1691: places of the wars. Natural Earth coast; the places are printed from the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10.9, 2.4, 49.8, 58.2, width=11.6).land().lakes()
    m.scalebar(200, "sw")
    m.save(__file__, "kingdoms")
