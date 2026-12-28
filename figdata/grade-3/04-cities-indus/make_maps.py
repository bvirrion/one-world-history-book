"""The cities of the Indus and the sea road to Ur, for grade 3."""
from atlas import Map

if __name__ == "__main__":
    Map(43, 80, 18.5, 35, width=12.6).land().lakes().rivers().scalebar(500).save(__file__, "indus")
