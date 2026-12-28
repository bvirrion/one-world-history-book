"""North China about 1200 and 1000 BC: the Shang and the early Zhou zones."""
from atlas import Map

if __name__ == "__main__":
    m = Map(100, 124, 27, 42.5, width=12.4).land().lakes().rivers()
    # the outline of Cliopatria leaves out the Wei valley, homeland and capital of the Zhou: added as an area of our own
    m.area([(106.5, 34.3), (107.2, 34.8), (108.3, 34.95), (109.4, 35.0), (110.5, 34.9), (110.4, 34.5), (109.5, 34.15),
            (108.4, 34.0), (107.2, 34.05)], "mapB")
    m.polity("Zhou Dynasty", -1000, "mapB").polity("Shang Dynasty", -1200, "mapA").scalebar(300).save(__file__, "china")
