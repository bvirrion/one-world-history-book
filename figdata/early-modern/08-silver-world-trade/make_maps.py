"""Map of chapter 8: the routes of silver, on a map from the eastern Atlantic round to the middle of the Atlantic."""
from atlas import Map

m = Map(-20, 340, -46, 64, width=15.0).land().lakes()
m.save(__file__, "silver-routes")
