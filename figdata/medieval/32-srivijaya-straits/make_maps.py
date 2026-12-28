"""Map of chapter 32: the straits, ports as places. No borders: the extent of Srivijaya is not known."""
from atlas import Map

if __name__ == "__main__":
    m = Map(91, 119, -10, 14, width=11.0).land().lakes().rivers(["Mekong"])
    m.scalebar(500)
    m.save(__file__, "straits")
