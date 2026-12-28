"""Map of chapter 31: the Atlantic with the ports of the slave trade (coast only; the routes are drawn in the chapter)."""
from atlas import Map

m = Map(-92, 46, -37, 57, width=15.2).land().lakes().rivers(["Niger", "Congo", "Amazonas", "Mississippi"])
m.scalebar(2000)
m.save(__file__, "atlantic")
