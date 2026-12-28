"""Map of chapter 3: nuclear test sites and early missile fields; coasts only, no borders."""
from atlas import Map

if __name__ == "__main__":
    Map(-170, 180, -48, 78, width=15).land().lakes().save(__file__, "sites")
