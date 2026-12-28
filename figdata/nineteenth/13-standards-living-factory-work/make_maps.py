"""Chapter 13 of Book 6: Europe, for the first factory laws."""
from atlas import Map

m = Map(-11, 30, 36, 62.5, width=10.5)
m.land()
m.save(__file__, "laws")
