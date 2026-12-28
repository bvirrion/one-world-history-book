"""The roads of silver about 1600, on a map from the eastern Atlantic round to the middle of the Atlantic."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-22, 338, -44, 62, width=15.2).land().lakes()
    m.save(__file__, "roads")
