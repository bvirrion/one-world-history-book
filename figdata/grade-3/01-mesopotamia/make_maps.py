"""The plain between the Euphrates and the Tigris with the cities of the chapter, after the script of Book 3, chapter 6."""
from atlas import Map

if __name__ == "__main__":
    Map(41.5, 50.5, 29.4, 36.6, width=8.6).land().lakes().rivers().scalebar(100).save(__file__, "cities")
