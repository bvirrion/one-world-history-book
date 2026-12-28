"""Map of chapter 6: plants, animals and diseases between the hemispheres."""
from atlas import Map

m = Map(-128, 146, -36, 62, width=15).land()
m.save(__file__, "world")
