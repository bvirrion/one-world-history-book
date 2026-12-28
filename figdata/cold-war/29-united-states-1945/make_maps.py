"""The United States after 1945: relief and coast only (no state borders in the atlas); routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-125, -66, 24, 50, width=12).land()
    m.polity("United States of America", 1970, "mapB", 0.35)
    m.save(__file__, "usa")
