"""The same scale twice: Britain and the Low Countries, and eastern China, about 1750. No borders: the maps compare distances."""
from atlas import Map

if __name__ == "__main__":
    b = Map(-8, 8, 49.6, 56.4, width=7.4).land()
    b.scalebar(200, corner="nw")
    b.save(__file__, "britain")
    c = Map(105, 123, 29.6, 40.4, width=11.3).land().rivers(["Yangtze"]).rivers(["Yellow River"], cut=3)
    c.scalebar(200, corner="nw")
    c.save(__file__, "china")
