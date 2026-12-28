"""Chapter 2: pages of Joly's Dialogues (1864-65) and of the English 'Protocols' (1920) that Philip Graves printed side by side in
The Times of 16-18 August 1921. Every pair for which the articles name a page of both books; pamphlet of 1921, pages 8-15.
Row crf:pro-pairs of sources/ledger/book9A.md."""
import math

import pandas as pd

from figout import write_table

# (page of the Dialogues, page of the Protocols)
PAIRS = [(9, 2), (11, 3), (43, 15), (63, 20), (135, 41), (141, 43), (145, 44), (159, 51), (207, 65), (250, 77)]


def pairs():
    return pd.DataFrame(PAIRS, columns=["dialogues", "protocols"])


def chance_same_order(n):
    """Chance that n passages taken over in random order stand in the order of the original."""
    return 1 / math.factorial(n)


def orders_with_one_moved(n):
    """Orders of n passages in which at most one stands out of place: 1 + (n-1)^2 (checked by enumeration in the test)."""
    return 1 + (n - 1) ** 2


if __name__ == "__main__":
    write_table(pairs(), __file__, "pairs")
