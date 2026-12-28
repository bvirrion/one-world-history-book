"""The Indian Ocean about 1700: cloth regions of India (areas) and the Mughal Empire."""
from atlas import Map

if __name__ == "__main__":
    m = Map(28, 126, -22, 36, width=15).land().lakes().rivers(["Indus", "Ganges"])
    m.polity("Mughal Empire", 1700, "mapH", opacity=0.35)
    m.area([(69.5, 21.0), (70, 23.5), (72.5, 24.3), (74.3, 23.4), (74, 21), (72.9, 20.2), (71, 20.7)], "mapA")
    m.area([(79.8, 10.3), (78.3, 10.8), (78.6, 13.5), (79.5, 16.2), (81.5, 17.9), (82.6, 17.2), (80.4, 15.6), (80.2, 13)], "mapC")
    m.area([(87, 22), (86.8, 24.8), (89, 25.6), (91.2, 24.6), (91, 22.6), (89, 21.8)], "mapF")
    m.scalebar(1000)
    m.save(__file__, "ocean1700")
