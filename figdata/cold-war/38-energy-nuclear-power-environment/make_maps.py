"""Chernobyl: the 30 km zone and the three main areas of caesium deposition, drawn roughly
round the places that UNSCEAR 2008, annex D, names (no map was traced)."""
import math

from atlas import Map


def ring(lon, lat, a_km, b_km, tilt=0, n=40):
    """An ellipse round a place: half axes in km, tilt in degrees."""
    t = math.radians(tilt)
    out = []
    for k in range(n):
        u = 2 * math.pi * k / n
        x, y = a_km * math.cos(u), b_km * math.sin(u)
        x, y = x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)
        out.append((lon + x / (111.32 * math.cos(math.radians(lat))), lat + y / 111.32))
    return out


if __name__ == "__main__":
    m = Map(22, 42.5, 48, 57.5, width=13.0)
    m.land()
    m.lakes()
    m.area(ring(31.6, 53.0, 135, 60, 28), "mapC")       # Gomel-Mogilev-Bryansk
    m.area(ring(36.4, 53.8, 90, 45, 25), "mapC")        # Kaluga-Tula-Orel
    m.area(ring(29.6, 51.2, 85, 35, 5), "mapC")         # west of the reactor
    m.line(ring(30.1, 51.39, 30, 30) + ring(30.1, 51.39, 30, 30)[:1], "black, line width=0.8pt")
    m.scalebar(200)
    m.save(__file__, "chernobyl")
