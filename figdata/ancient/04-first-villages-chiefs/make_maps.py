"""Map 1: villages, tombs and mass graves from the Atlantic to the Jordan. Map 2: Liangzhu in the lower Yangtze."""
from atlas import Map

if __name__ == "__main__":
    Map(-11, 45, 30.5, 57, width=14.5).land().lakes().rivers().scalebar(500).save(__file__, "west")
    Map(116.5, 123.5, 29, 33.3, width=7).land().lakes().rivers().scalebar(100).save(__file__, "yangtze")
