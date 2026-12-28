"""Chapter 5: calendar arithmetic. Every date is turned into a Julian day number (the count of days since
1 January 4713 BC of the Julian calendar) and from there into any other calendar. Calculations, no data.
Years BC are negative astronomical years: 763 BC is -762."""
import pandas as pd

from figout import write_table

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def julian(y, m, d):
    a = (14 - m) // 12
    y2, m2 = y + 4800 - a, m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083


def gregorian(y, m, d):
    a = (14 - m) // 12
    y2, m2 = y + 4800 - a, m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045


def back(n, f):
    """Year, month, day of day number n in the calendar f (julian or gregorian)."""
    y = int((n - 1721424) / 365.25) - 1
    while f(y + 1, 1, 1) <= n:
        y += 1
    m = max(k for k in range(1, 13) if f(y, k, 1) <= n)
    return y, m, n - f(y, m, 1) + 1


def hijri(y, m, d):
    """The arithmetical Islamic calendar (30-year cycle), 1 Muharram 1 = Friday 16 July 622."""
    return d + 29 * (m - 1) + m // 2 + 354 * (y - 1) + (11 * y + 3) // 30 + 1948439


def hijri_back(n):
    y = max(k for k in range(1, 1600) if hijri(k, 1, 1) <= n)
    m = max(k for k in range(1, 13) if hijri(y, k, 1) <= n)
    return y, m, n - hijri(y, m, 1) + 1


def ethiopian(y, m, d):
    """Thirteen months, twelve of 30 days; year 1 begins on 29 August AD 8 of the Julian calendar."""
    return 1724220 + 365 * (y - 1) + y // 4 + 30 * (m - 1) + d


def republican(y, m, d):
    """French Republican calendar, years 1 to 14; years 3, 7 and 11 had 366 days."""
    return gregorian(1792, 9, 22) + 365 * (y - 1) + y // 4 + 30 * (m - 1) + d - 1


def weekday(n):
    return WEEKDAYS[n % 7]


def cycle60(n):
    """Number of the day, 1 to 60, in the Chinese cycle of sixty days."""
    return (n - 11) % 60 + 1


def long_count(n):
    r, out = n - 584283, []
    for unit in (144000, 7200, 360, 20, 1):
        out.append(r // unit)
        r %= unit
    return tuple(out)


def gap(y):
    """Days by which the Gregorian calendar is ahead of the Julian one on 1 March of year y."""
    return julian(y, 3, 1) - gregorian(y, 3, 1)


if __name__ == "__main__":
    rows = [(1500, gap(1500))]
    for y in range(1501, 2101):
        if gap(y) != gap(y - 1):
            rows += [(y, gap(y - 1)), (y, gap(y))]
    rows.append((2100, gap(2100)))
    write_table(pd.DataFrame(sorted(set(rows)), columns=["year", "days"]), __file__, "gap")
    marks = (1582, 1700, 1752, 1918)  # Rome, Protestant Germany, Britain, Russia change
    write_table(pd.DataFrame([(y, gap(y)) for y in marks], columns=["year", "days"]), __file__, "marks")
