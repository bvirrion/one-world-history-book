"""Chapter 25 of Book 2: the states of 1861 (areas drawn for chapter 20 of Book 6), and the north-west of the plains, 1855-1890."""
import importlib.util
from pathlib import Path

from atlas import Map

SIX = Path(__file__).resolve().parents[2] / "nineteenth" / "20-american-civil-war-reconstruction" / "make_maps.py"
# Treaty of 1868, article 2: the Missouri from the 46th parallel to the line of Nebraska, 43 north, west to 104, north to 46.
SIOUX_1868 = [(-100.55, 46.0), (-100.3, 45.5), (-100.3, 45.0), (-100.5, 44.45), (-99.6, 44.1), (-99.4, 43.7), (-98.8, 43.2), (-98.5, 43.0), (-104.05, 43.0),
              (-104.05, 46.0)]
# Treaties of 1855 and 1863, simplified from the rivers and ridges they name.
NEZ_1855 = [(-117.0, 46.9), (-118.17, 46.55), (-117.75, 46.05), (-117.9, 45.5), (-117.3, 45.05), (-116.9, 45.0), (-116.3, 45.3), (-115.9, 45.45), (-115.3, 45.9),
            (-115.4, 46.6), (-116.3, 46.9)]
NEZ_1863 = [(-117.0, 46.45), (-116.1, 46.52), (-115.9, 46.2), (-116.4, 46.0), (-116.9, 46.05)]
MISSOURI = ([(-95.95, 41.25), (-96.4, 42.5), (-97.4, 42.87)] + SIOUX_1868[7::-1]
            + [(-100.8, 46.8), (-101.4, 47.5), (-103.9, 48.0), (-106.0, 48.0), (-108.9, 47.75), (-110.7, 47.8), (-111.5, 47.2)])
RAILWAY = [(-95.95, 41.25), (-98.4, 40.9), (-100.8, 41.1), (-104.8, 41.1), (-107.3, 41.8), (-111.0, 41.25), (-112.5, 41.6), (-115.8, 40.85), (-118.8, 40.2)]

if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("six", SIX)
    six = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(six)
    m = Map(-107, -66, 24, 48.5, width=11.5).land().lakes()
    m.polity("United States of America", 1900, "mapA", opacity=0.45)
    six.draw_groups(m)
    m.scalebar(500, "se").save(__file__, "states-1861")
    w = Map(-119, -96, 38.9, 49.3, width=13).land().lakes()
    w.area(SIOUX_1868, "mapB").area(NEZ_1855, "mapC").area(NEZ_1863, "mapB")
    w.line(MISSOURI, "mapRiver, line width=0.8pt")
    w.line(RAILWAY, "black, line width=1pt, dash pattern=on 3pt off 1pt")
    w.scalebar(300, "sw").save(__file__, "plains")
