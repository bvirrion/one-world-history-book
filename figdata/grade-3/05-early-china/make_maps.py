"""North and central China with its two great rivers, for grade 3."""
from atlas import Map

if __name__ == "__main__":
    Map(99, 125, 26.5, 42, width=11.5).land().lakes().rivers().scalebar(300).save(__file__, "china")
