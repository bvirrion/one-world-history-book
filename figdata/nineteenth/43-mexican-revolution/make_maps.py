"""Map of chapter 43: Mexico in 1910 (Cliopatria; the data set has no Mexican borders for 1913-1919)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-118, -86, 14, 33, width=11).land()
    m.polity("Mexico", 1910, "mapA", opacity=0.4)
    m.scalebar(500)
    m.save(__file__, "mexico")
