"""The Indus civilisation and its sea trade about 2300 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(43, 82, 16.5, 36.5, width=14.5).land().lakes().rivers()
    m.polity("Indus Valley Civilization", -2300, "mapA").scalebar(500).save(__file__, "indus")
