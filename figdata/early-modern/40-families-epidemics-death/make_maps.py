"""Map of chapter 40: the last great plagues, the voyage of 1720 and Hajnal's line."""
from atlas import Map

m = Map(-10.5, 40.5, 32, 61, width=11).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Volga"])
# the ship of 1720: Sidon, Tripoli, Cyprus, Livorno, Marseille (own drawing between the ports)
m.line([(35.2, 33.6), (35.6, 34.4), (33.6, 34.4), (30, 34.2), (24, 34.3), (19, 35.8), (15.6, 36.2), (12.2, 37.2), (10.6, 38.8),
        (10.0, 41), (10.2, 43.4), (8.6, 43.7), (5.5, 43.1)], "omProp, line width=1pt, densely dashed")
m.line([(13.8, 45.6), (30.3, 59.9)], "omDef, line width=1.2pt")
m.scalebar(500, corner="sw")
m.save(__file__, "plagues")
