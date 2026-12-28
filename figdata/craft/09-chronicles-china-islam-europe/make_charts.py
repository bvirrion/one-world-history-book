"""Chapter 9. The comet of 1066 in the books of four cities: days on which each book says that it was seen, as days of April 1066
(1 = 1 April, 31 = 1 May, 68 = 7 June), old calendar. Kaifeng: Song History, ch. 56 (2 April, 67 days, back in the evening on 24 April).
Baghdad: Ibn al-Jawzi (10 Jumada I to Sunday in the last six days of the month; back on Tuesday evening, ten days more).
England: Anglo-Saxon Chronicle (24 April, "all the week"). Constantinople: Attaleiates (May, forty days; first day not given)."""
import pandas as pd

from figout import write_table
from sky import julian_day

STEMS, BRANCHES = "jia yi bing ding wu ji geng xin ren gui".split(), "zi chou yin mao chen si wu wei shen you xu hai".split()
WEEK = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()


def day_number(year, month, day):
    return int(julian_day(year, month, day) + 0.5)


def sexagenary(year, month, day):
    n = (day_number(year, month, day) + 49) % 60
    return STEMS[n % 10] + BRANCHES[n % 12]


def weekday(year, month, day):
    return WEEK[day_number(year, month, day) % 7]


def islamic(year, month, day):
    """Julian day number in the usual table of the Islamic calendar; the crescent as seen may differ by a day."""
    return day + (59 * (month - 1) + 1) // 2 + (year - 1) * 354 + (3 + 11 * year) // 30 + 1948439


APRIL = day_number(1066, 4, 1) - 1


def bars():
    baghdad = islamic(458, 5, 10) - APRIL
    rows = [("Kaifeng", 4, 2, 2 + 66), ("Baghdad", 3, baghdad, 23), ("Baghdad", 3, 25, 25 + 9), ("England", 2, 24, 30),
            ("Constantinople", 1, 31, 31 + 39)]
    return pd.DataFrame(rows, columns=["place", "row", "first", "last"])


def turn():
    """Evenings on which the books say that the comet was back after sunset."""
    return pd.DataFrame([("Kaifeng", 4, 24), ("Baghdad", 3, 25), ("England", 2, 24)], columns=["place", "row", "day"])


if __name__ == "__main__":
    b = bars()
    b["middle"] = (b["first"] + b["last"]) / 2
    b["half"] = (b["last"] + 1 - b["first"]) / 2
    write_table(b[b.place != "Constantinople"], __file__, "bars")
    write_table(b[b.place == "Constantinople"], __file__, "constantinople")  # only the month is given
    write_table(turn(), __file__, "turn")
