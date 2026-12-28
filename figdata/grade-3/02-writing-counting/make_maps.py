"""Egypt and Mesopotamia with the places of the chapter where early writing was found."""
from atlas import Map

if __name__ == "__main__":
    Map(27.5, 50.5, 23.8, 37.6, width=11).land().lakes().rivers().scalebar(500).save(__file__, "places")
