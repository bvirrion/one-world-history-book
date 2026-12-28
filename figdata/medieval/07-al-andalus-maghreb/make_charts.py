"""Chapter 7: area of the Iberian peninsula under Muslim rulers, measured on the drawn borders of the atlas."""
from math import radians, sin

import pandas as pd

from atlas import clip_ring, polity
from figout import write_table

EMIR, CAL, TAIF = "Emirate of Córdoba", "Caliphate of Córdoba", "(Taifas of Iberia)"
STATES = {760: [EMIR], 800: [EMIR], 850: [EMIR], 900: [EMIR], 950: [CAL], 1000: [CAL], 1040: [TAIF], 1080: [TAIF],
          1100: ["Almoravid Dynasty", TAIF], 1130: ["Almoravid Dynasty"], 1160: ["Almohad Caliphate", TAIF],
          1200: ["Almohad Caliphate"], 1220: ["Almohad Caliphate"], 1250: ["Emirate of Granada"],
          1300: ["Emirate of Granada"], 1400: ["Emirate of Granada"], 1450: ["Emirate of Granada"],
          1490: ["Emirate of Granada"]}
# two boxes keep the African coast out: north of 35.96 west of Greenwich, north of 38 to the east (with the Balearics)
BOXES = ((-10.0, 0.0, 35.96, 44.0), (0.0, 4.6, 38.0, 43.0))
R = 6371.0


def ring_area(pts):
    """Area on the sphere of a ring in degrees, by the equal-area projection (sides taken as straight there)."""
    q = [(R * radians(x), R * sin(radians(y))) for x, y in pts]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))) / 2


def iberian_area(name, year):
    tot = 0.0
    for poly in polity(name, year):
        for i, ring in enumerate(poly):
            for w, e, s, n in BOXES:
                c = clip_ring([tuple(p) for p in ring], w, e, s, n)
                if len(c) > 2:
                    tot += ring_area(c) * (1 if i == 0 else -1)
    return tot


if __name__ == "__main__":
    rows = [(y, round(sum(iberian_area(n, y) for n in ns) / 1000)) for y, ns in STATES.items()]
    write_table(pd.DataFrame(rows, columns=["year", "area"]), __file__, "area")
