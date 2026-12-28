"""Map 1: copper, tin and trade from Cornwall to Central Asia. Map 2: the donkey road from Assur to Kanesh."""
from atlas import Map

if __name__ == "__main__":
    Map(-11, 73, 23, 57, width=15).land().lakes().rivers().scalebar(1000).save(__file__, "metals")
    Map(32, 48.5, 31, 41.5, width=9).land().lakes().rivers().scalebar(200).save(__file__, "kanesh")
