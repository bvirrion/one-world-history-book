"""Chapter 4: in how many ways can a row of n equal upright strokes (minims) be read?
i has one stroke, n and u have two each, m has three. A calculation, no data."""
import pandas as pd

from figout import write_table


def readings(n, i_marked=False):
    """Ways to cut n strokes into letters. With i_marked, every i carries a sign, so that no unmarked stroke is an i."""
    a = [1]
    for k in range(1, n + 1):
        one = 0 if i_marked else a[k - 1]
        two = 2 * a[k - 2] if k >= 2 else 0
        three = a[k - 3] if k >= 3 else 0
        a.append(one + two + three)
    return a[n]


STROKES = {"i": 1, "n": 2, "u": 2, "m": 3}


def strokes(word):
    return sum(STROKES[c] for c in word)


if __name__ == "__main__":
    write_table(pd.DataFrame({"n": range(1, 11), "plain": [readings(n) for n in range(1, 11)],
                              "marked": [readings(n, True) for n in range(1, 11)]}), __file__, "minims")
