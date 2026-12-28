"""Chapter 11 of Book 6: the world, for the voyages of Darwin and Wallace."""
from atlas import Map

m = Map(-180, 180, -58, 62, width=15)
m.land()
m.save(__file__, "voyages")
