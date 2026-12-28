"""Places of the new industries, 1859-1913; the places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-125, 145, -40, 65, width=15).land().lakes().scalebar(3000, "sw").save(__file__, "places")
