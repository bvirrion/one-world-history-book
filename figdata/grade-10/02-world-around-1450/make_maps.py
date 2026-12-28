"""The world about 1450: ten states. Names are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-112, 145, -38, 60, width=15.2).land().lakes()
    for name, colour in (("Ming Dynasty", "mapB"), ("Timurid Empire", "mapA"), ("Mamluk Sultanate", "mapD"),
                         ("Ottoman Empire", "mapC"), ("Vijayanagara Empire", "mapE"), ("Majapahit", "mapA"),
                         ("Ethiopian Empire", "mapB"), ("Mali Empire", "mapE"), ("Aztec Triple Alliance", "mapC"),
                         ("Inca Empire", "mapD")):
        m.polity(name, 1450, colour)
    m.save(__file__, "world1450")
