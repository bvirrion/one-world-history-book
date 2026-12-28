"""The straits, the Aegean and the Adriatic in 1453: where the witnesses of the siege lived and wrote."""
from atlas import Map

m = Map(11, 33, 35.5, 46.3, width=12.5).land().lakes().rivers(["Danube"])
m.polity("Republic of Venice", 1453, "mapB")
m.polity("Serbian Despots", 1453, "mapD")
m.polity("Ottoman Empire", 1453, "mapA")
m.scalebar(300)
m.save(__file__, "witnesses1453")
