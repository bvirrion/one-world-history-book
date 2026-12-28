"""Base map of Europe for the observatories and academies; the places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-9, 33, 39, 61, width=12.4).land().lakes().rivers(["Rhine", "Danube", "Vistula"])
    m.scalebar(400, "sw")
    m.save(__file__, "europe")
