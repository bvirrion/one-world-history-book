"""Chapter 38: published estimates of the population of Great Zimbabwe, lowest and highest (Chirikure and others 2017).

The high value of the third row is the one in general use since. A single figure is drawn as a bar 120 wide, so that it shows. The last row is their own model for the main period, 287 houses with 4 to 7 people each.
"""
from pathlib import Path

ROWS = [("Garlake 1973", 1000, 2500), ("Huffman 1977", 11000, 11000), ("Huffman 1986", 18000, 20000), ("Chirikure 2017", 287 * 4, 287 * 7)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out" / "people.csv"
    out.parent.mkdir(exist_ok=True)
    out.write_text("who,low,span\n" + "".join("%s,%d,%d\n" % (a, b, max(c - b, 120)) for a, b, c in ROWS))
