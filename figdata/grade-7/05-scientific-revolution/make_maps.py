"""Places of the astronomers of chapter 39 on a map of Europe."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-7, 26, 40, 59, width=12.6).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Elbe"])
    m.scalebar(300, "sw")
    m.save(__file__, "europe")
