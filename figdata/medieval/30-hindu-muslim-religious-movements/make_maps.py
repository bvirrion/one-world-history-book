"""Map of chapter 30: places of the bhakti singers, the Sufi lodges and the events told in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(67, 93, 7, 35.5, width=8.0).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.scalebar(500)
    m.save(__file__, "movements")
