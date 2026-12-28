"""Magna Carta 1215: the 63 clauses sorted by subject, one subject each (our sorting, listed below)."""
from cited import load_cited
from figout import write_table

SUBJECTS = {
    "debts": [9, 10, 11],
    "forests": [44, 47, 48],
    "church, guarantee, all free men": [1, 60, 61, 63],
    "towns, trade and travel": [13, 33, 35, 41, 42],
    "the king's officers": [23, 25, 28, 30, 31],
    "hostages, mercenaries, past wrongs": [49, 50, 51, 52, 53, 55, 56, 57, 58, 59, 62],
    "courts and judges": [17, 18, 19, 20, 21, 22, 24, 34, 36, 38, 39, 40, 45, 54],
    "the king as feudal lord": [2, 3, 4, 5, 6, 7, 8, 12, 14, 15, 16, 26, 27, 29, 32, 37, 43, 46],
}

if __name__ == "__main__":
    c = load_cited(__file__, "clauses")
    c.insert(0, "y", range(1, len(c) + 1))
    write_table(c.drop(columns=["ledger", "subject"]), __file__, "clauses")
