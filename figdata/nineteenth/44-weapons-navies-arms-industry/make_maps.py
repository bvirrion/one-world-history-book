"""Chapter 44 of Book 6: arms works and dockyards named in the chapter, about 1910 (no borders)."""
from atlas import Map

if __name__ == "__main__":
    Map(-10, 36, 42, 62, width=13).land().lakes().save(__file__, "works")
