"""Southern Africa in 1976; towns and battlefields are typed in the chapter."""
from atlas import Map

# South-West Africa (Namibia) from its frontiers: the Kunene and the Okavango, the Caprivi Strip, 21 and 20 degrees east, the Orange
SWA = [(11.8, -17.25), (12.5, -18.7), (13.3, -20.5), (14.3, -22.3), (14.5, -23.2), (14.8, -25.0), (15.3, -26.9), (16.45, -28.6),
       (17.3, -28.2), (17.5, -28.7), (18.2, -28.9), (19.0, -28.95), (20.0, -28.4), (20.0, -22.0), (21.0, -22.0), (21.0, -18.3),
       (23.3, -18.0), (23.6, -18.45), (24.5, -18.05), (25.25, -17.78), (24.3, -17.48), (23.4, -17.62), (21.4, -17.93), (18.9, -17.8),
       (18.4, -17.39), (14.0, -17.42), (13.0, -16.98)]

if __name__ == "__main__":
    m = Map(10, 41, -35.5, -7, width=13).land()
    m.polity("South Africa", 1976, "mapA", 0.5)
    m.area(SWA, "mapC")
    m.polity("Republic of Botswana", 1976, "mapE", 0.4)
    m.polity("Rhodesia", 1976, "mapF", 0.4)
    m.polity("People's Republic of Angola", 1976, "mapB", 0.4)
    m.polity("Mozambique", 1976, "mapB", 0.4)
    m.scalebar(500).save(__file__, "southern1976")
