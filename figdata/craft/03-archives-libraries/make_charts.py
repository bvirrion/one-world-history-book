"""Chapter 3: what is left, about 2000, of 1,000 sheets written in a given year in an INVENTED town archive.
Ordinary loss 0.2 per cent a year; a fire in 1650 spares three sheets in ten; a sorting in 1890 keeps two in ten.
A calculation, no data. Also the Stasi sacks: sheets still to be put together (row crf:arc-sacks)."""
import pandas as pd

from figout import write_table

LOSS, FIRE, FIRE_LEFT, SORT, SORT_LEFT, NOW = 0.002, 1650, 0.3, 1890, 0.2, 2000


def left(year):
    share = (1 - LOSS) ** (NOW - year)
    if year < FIRE:
        share *= FIRE_LEFT
    if year < SORT:
        share *= SORT_LEFT
    return 1000 * share


def curve():
    years = sorted(set(range(1300, 2000, 10)) | {1649, 1889})
    return pd.DataFrame({"year": years, "left": [left(y) for y in years]})


def sacks(all_sacks=16000, done=600, sheets=1.7e6):
    per_sack = sheets / done
    return per_sack, (all_sacks - done) * per_sack


if __name__ == "__main__":
    write_table(curve(), __file__, "left")
