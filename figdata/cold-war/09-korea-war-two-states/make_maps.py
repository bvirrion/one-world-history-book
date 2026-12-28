"""Map of chapter 9: the two Korean states of 1949, for the front lines of 1950 and 1953."""
from atlas import Map

if __name__ == "__main__":
    m = Map(123, 132, 33, 43.5, width=8.6).land()
    m.polity("Democratic People's Republic of Korea", 1949, "mapB", opacity=0.35)
    m.polity("Republic of Korea", 1949, "mapA", opacity=0.35)
    m.lakes().scalebar(100, corner="se").save(__file__, "korea")
