"""Map of chapter 12: Africa, Asia and eastern Europe without borders."""
from atlas import Map

if __name__ == "__main__":
    Map(-22, 165, -20, 74, width=13.2).land().save(__file__, "places")
