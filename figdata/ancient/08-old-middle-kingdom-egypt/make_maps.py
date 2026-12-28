"""The Nile valley and Lower Nubia about 1800 BC, with the Middle Kingdom's approximate extent."""
from atlas import Map

if __name__ == "__main__":
    m = Map(23.5, 37.5, 20.3, 33, width=10.5).land().lakes().rivers()
    m.polity("Middle Kingdom of Egypt", -1800, "mapA").scalebar(200).save(__file__, "nile")
