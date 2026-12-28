"""Chapter 7: height of the sun through the day, to test the date and hour written under a photograph. A calculation, no data.
Declination by the short formula of the Astronomical Almanac (good to about 0.01 degree); hours by the sun, so 12 is when the
sun stands highest. (A plain cosine curve is wrong by up to a degree, enough to spoil a sentence about a shadow.)"""
import math
from datetime import date

import pandas as pd

from figout import write_table

PETROGRAD, BERLIN = 59.94, 52.52
STORMING, REICHSTAG = date(1917, 11, 7), date(1945, 5, 2)


def declination(day):
    """Declination of the sun in degrees at noon of a Gregorian date."""
    n = day.toordinal() - date(2000, 1, 1).toordinal()
    lon = 280.460 + 0.9856474 * n
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(lon + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    return math.degrees(math.asin(math.sin(math.radians(23.439 - 0.0000004 * n)) * math.sin(lam)))


def height(lat, day, hour):
    """Height of the sun in degrees at latitude lat on a date, hour by the sun."""
    dec, lat = math.radians(declination(day)), math.radians(lat)
    s = math.sin(lat) * math.sin(dec) + math.cos(lat) * math.cos(dec) * math.cos(math.radians(15 * (hour - 12)))
    return math.degrees(math.asin(s))


def shadow(h):
    """Length of the shadow of a thing one unit tall."""
    return 1 / math.tan(math.radians(h))


if __name__ == "__main__":
    hours = [i / 4 for i in range(16, 81)]
    write_table(pd.DataFrame({"hour": hours, "petrograd": [round(height(PETROGRAD, STORMING, h), 2) for h in hours],
                              "berlin": [round(height(BERLIN, REICHSTAG, h), 2) for h in hours]}), __file__, "sun")
