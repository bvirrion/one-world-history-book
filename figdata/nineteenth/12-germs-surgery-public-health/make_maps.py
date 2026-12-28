"""Chapter 12 of Book 6: the world between Quebec and Canton, for the cholera of 1817-1837."""
from atlas import Map

m = Map(-100, 125, -8, 64, width=15)
m.land()
m.save(__file__, "cholera")
