"""World map of chapter 3; the routes are drawn in the chapter."""
from atlas import Map

m = Map(-128, 178, -57, 58, width=15).land()
m.save(__file__, "world")
