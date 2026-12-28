"""Reports of inoculation with smallpox before 1770: coasts only, no borders."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-82, 124, 4, 62, width=15)
    m.land()
    m.lakes()
    m.save(__file__, "world")
