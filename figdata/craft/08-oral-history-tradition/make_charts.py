"""Chapter 8. (1) A list of kings that can be checked: accession of the 36 Ottoman sultans (Alderson 1956, table XVIII), generation by hand
from the family tables of the same book. (2) Total eclipses near the Kuba country, 1600-1760, computed; dates, hours and widths from NASA's
Five Millennium Catalog. The capital of the Kuba is taken at 5.0 S, 21.3 E."""
import pandas as pd

from eclipse import distance, shadow_path
from figout import write_table

# accession (first one only), generation counted from Osman I
SULTANS = [("Osman I", 1300, 1), ("Orhan", 1324, 2), ("Murad I", 1360, 3), ("Bayezid I", 1389, 4), ("Mehmed I", 1413, 5),
           ("Murad II", 1421, 6), ("Mehmed II", 1444, 7), ("Bayezid II", 1481, 8), ("Selim I", 1512, 9), ("Suleiman I", 1520, 10),
           ("Selim II", 1566, 11), ("Murad III", 1574, 12), ("Mehmed III", 1595, 13), ("Ahmed I", 1603, 14), ("Mustafa I", 1617, 14),
           ("Osman II", 1618, 15), ("Murad IV", 1623, 15), ("Ibrahim", 1640, 15), ("Mehmed IV", 1648, 16), ("Suleiman II", 1687, 16),
           ("Ahmed II", 1691, 16), ("Mustafa II", 1695, 17), ("Ahmed III", 1703, 17), ("Mahmud I", 1730, 18), ("Osman III", 1754, 18),
           ("Mustafa III", 1757, 18), ("Abdulhamid I", 1774, 18), ("Selim III", 1789, 19), ("Mustafa IV", 1807, 19), ("Mahmud II", 1808, 19),
           ("Abdulmecid I", 1839, 20), ("Abdulaziz", 1861, 20), ("Murad V", 1876, 21), ("Abdulhamid II", 1876, 21), ("Mehmed V", 1909, 21),
           ("Mehmed VI", 1918, 21)]
GENERATION = 30  # years, father to child

KUBA = (-5.0, 21.3)
# date, dynamical time of greatest eclipse in hours, TD - UT in seconds, width of the zone of totality at greatest eclipse in km
TOTAL = {"e1619": ((1619, 7, 11), 10 + 29 / 60 + 59 / 3600, 95, 255), "e1640": ((1640, 11, 13), 14 + 11 / 60 + 19 / 3600, 63, 173),
         "e1676": ((1676, 12, 5), 7 + 42 / 60 + 8 / 3600, 17, 162), "e1680": ((1680, 3, 30), 10 + 32 / 60 + 1 / 3600, 14, 197),
         "e1701": ((1701, 8, 4), 9 + 31 / 60 + 44 / 3600, 8, 193)}


def path(key):
    date, hour, dt, _ = TOTAL[key]
    return shadow_path(*date, hour, dt)


def nearest(key):
    return min(distance(p[1:], KUBA) for p in path(key))


if __name__ == "__main__":
    n = len(SULTANS)
    write_table(pd.DataFrame({"number": range(1, n + 1), "real": [s[1] for s in SULTANS],
                              "each_a_son": [1918 - GENERATION * (n - i) for i in range(1, n + 1)]}), __file__, "sultans")
    for key in TOTAL:
        pts = [p for p in path(key) if 9 <= p[2] <= 34 and -17 <= p[1] <= 9]
        write_table(pd.DataFrame({"lon": [round(p[2], 2) for p in pts], "lat": [round(p[1], 2) for p in pts]}), __file__, key)
    write_table(pd.DataFrame({"lon": [KUBA[1]], "lat": [KUBA[0]]}), __file__, "kuba")
