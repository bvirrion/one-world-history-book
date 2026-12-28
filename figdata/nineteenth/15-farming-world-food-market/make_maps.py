"""Chapter 15 of Book 6: the American wheat line moving west, Britain's wheat of 1900, Ireland by province."""
from atlas import Map

if __name__ == "__main__":
    Map(-107, -66, 28, 51, width=13).land().lakes().rivers(["Mississippi", "Ohio"]).save(__file__, "wheatline")
    Map(-130, 155, -45, 66, width=15).land().lakes().save(__file__, "bread")
    Map(-11.2, -4.9, 51.2, 55.6, width=8.5).land().lakes().save(__file__, "ireland")
