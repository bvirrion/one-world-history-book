"""Map of chapter 32: the plantation colonies about 1750, crops as areas (hand drawn, approximate)."""
from atlas import Map

SUGAR = "mapA"
TOBACCO = "mapC"
RICE = "mapE"
GOLD = "mapD"

m = Map(-92, -34, -25, 41, width=9.6).land().lakes().rivers(["Amazonas", "Mississippi"])
# sugar: Pernambuco to Bahia, Rio, the islands
m.area([(-37.6, -13.8), (-36.2, -10.4), (-35.2, -9), (-34.6, -7), (-35.6, -6.4), (-36.6, -9.2), (-38.6, -12.4), (-39.2, -14)], SUGAR)
m.area([(-44, -23.2), (-41, -22.6), (-41, -21.6), (-43.6, -22.4)], SUGAR)
m.area([(-78.6, 17.6), (-76, 17.6), (-76, 18.7), (-78.6, 18.7)], SUGAR)
m.area([(-74.6, 18), (-71.8, 18), (-71.7, 20.1), (-73.6, 20.1)], SUGAR)
m.area([(-61.9, 14.2), (-59.2, 12.8), (-59.2, 13.6), (-60.7, 16.6), (-62.4, 17.8), (-63, 17.2), (-61.7, 15.6)], SUGAR)
m.area([(-58.8, 7.2), (-54, 6.2), (-54, 5.4), (-58.4, 6.2)], SUGAR)
# tobacco: the Chesapeake; recess of Bahia
m.area([(-78.4, 36.2), (-75.9, 36.6), (-75.9, 39.3), (-77.6, 39.4)], TOBACCO)
# rice: the coast of South Carolina and Georgia
m.area([(-81.8, 31), (-79, 33.4), (-79.8, 34), (-82.2, 32)], RICE)
# gold: Minas Gerais
m.area([(-44.8, -21.4), (-42.8, -20.6), (-43, -17.8), (-44.8, -18.4)], GOLD)
m.scalebar(1000, corner="sw")
m.save(__file__, "plantations")
