"""Chapter 28 of Book 9: price of rice in 21 districts, December 1876 (Digby 1878, vol. 1, p. 35); map of the southern lines."""
from pathlib import Path

import pandas as pd
from atlas import Map
from figout import write_table

KG_PER_SEER = 2.06 * 0.45359237      # Digby: "A seer = 80 tolahs or 2.06 lbs."
RAIL = [
    [(72.85, 19.0), (75.8, 21.0)],
    [(72.85, 19.0), (73.86, 18.5), (75.9, 17.7), (77.35, 16.2), (77.4, 15.17), (78.8, 14.5), (80.27, 13.08)],
    [(77.4, 15.17), (76.92, 15.14)],
    [(80.27, 13.08), (78.15, 11.65), (77.72, 11.34), (77.0, 11.0), (75.8, 11.17)],
    [(79.85, 10.77), (79.13, 10.78), (78.7, 10.8), (77.72, 11.34)],          # Imperial Gazetteer 23 and 24: 1862, 1866
    [(78.7, 10.8), (78.12, 9.93), (77.9, 8.87), (78.15, 8.8)],                # 16 and 23: 1875 and 1876
]


def prices():
    d = pd.read_csv(Path(__file__).parent / "src" / "prices.csv")
    d["kg"] = (d.rice * KG_PER_SEER).round(1)
    d = d.sort_values(["rice", "district"], ascending=[True, False]).reset_index(drop=True)
    d["row"] = d.index + 1
    return d


if __name__ == "__main__":
    d = prices()
    write_table(d[d.rail == 1][["row", "kg"]], __file__, "rail")
    write_table(d[d.rail == 0][["row", "kg"]], __file__, "norail")
    m = Map(71.5, 87, 7.5, 21, width=8.6).land()
    for r in RAIL:
        m.line(r, "black!70, line width=1pt")
    m.scalebar(300, "se")
    m.save(__file__, "south")
