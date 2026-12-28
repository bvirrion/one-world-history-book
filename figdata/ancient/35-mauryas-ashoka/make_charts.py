"""Chapter 35: number of places with an edict of Ashoka on rock or on a pillar still in its place, by region."""
import pandas as pd
from figout import write_table
from make_maps import sites

REGIONS = ["northwest", "ganges", "west", "kalinga", "south"]


def counts():
    d = sites()
    rows = [(i, r, int(((d.region == r) & (d.kind == "rock")).sum()), int(((d.region == r) & (d.kind == "pillar")).sum()))
            for i, r in enumerate(REGIONS, 1)]
    return pd.DataFrame(rows, columns=["pos", "region", "rock", "pillar"])


if __name__ == "__main__":
    write_table(counts(), __file__, "sites")
