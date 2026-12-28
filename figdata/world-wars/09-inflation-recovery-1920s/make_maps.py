"""The Rhineland and the Ruhr in 1923. Hatched: German land west of the Rhine and the bridgeheads of Cologne, Coblenz and
Mainz (Treaty of Versailles, art. 428-429), and the Ruhr occupied from 11 January 1923 (schematic outline).
The state borders are those of 1931: for 1923 Cliopatria gives the occupied zones to the occupiers."""
import math

from atlas import Map, polity

BRIDGES = [(6.96, 50.94), (7.60, 50.36), (8.27, 50.0)]     # Cologne, Coblenz, Mainz
RUHR = [(6.77, 51.24), (6.73, 51.43), (6.62, 51.65), (7.0, 51.69), (7.4, 51.66), (7.66, 51.6), (7.63, 51.45), (7.3, 51.36),
        (7.02, 51.33)]
RHINE = [(8.23, 48.97), (8.40, 49.25), (8.46, 49.50), (8.36, 49.68), (8.45, 49.85), (8.27, 50.00), (7.92, 49.97), (7.73, 50.13),
         (7.60, 50.36), (7.40, 50.45), (7.12, 50.73), (6.96, 50.94), (6.80, 51.15), (6.73, 51.43), (6.60, 51.65), (6.35, 51.80), (6.05, 51.86)]


def near(ring, p):
    return min(range(len(ring)), key=lambda i: math.hypot((ring[i][0] - p[0]) * 0.64, ring[i][1] - p[1]))


def west_of_rhine():
    """The western frontier between Lauterbourg and Cleves, closed by the Rhine."""
    ring = max((r for poly in polity("Weimar Republic", 1931) for r in poly), key=len)[:-1]
    a, b = near(ring, RHINE[0]), near(ring, RHINE[-1])
    one = ring[a:b + 1] if a <= b else ring[a:] + ring[:b + 1]
    two = ring[b:a + 1] if b <= a else ring[b:] + ring[:a + 1]
    west = min((one, two[::-1]), key=lambda r: sum(x for x, _ in r) / len(r))
    return west + RHINE[::-1]


def bridgehead(lon, lat, km=30):
    k = math.cos(math.radians(lat))
    return [(lon + km / 111.3 / k * math.sin(math.radians(t)), lat + km / 111.3 * math.cos(math.radians(t))) for t in range(0, 181, 15)]


if __name__ == "__main__":
    m = Map(4, 10, 49, 52.6, width=11).land().lakes()
    m.polity("Weimar Republic", 1931, "mapA", 0.4).polity("French Third Republic", 1931, "mapC", 0.4)
    m.polity("Kingdom of Belgium", 1931, "mapB", 0.4).polity("Netherlands", 1931, "mapD", 0.4)
    m.area(west_of_rhine(), "mapC!75!black")
    for lon, lat in BRIDGES:
        m.area(bridgehead(lon, lat), "mapC!75!black")
    m.area(RUHR, "red!80!black").line(RUHR + RUHR[:1], "red!80!black, line width=0.7pt")
    m.line(RHINE, "mapRiver!80!black, line width=1pt")
    m.scalebar(100).save(__file__, "ruhr1923")
