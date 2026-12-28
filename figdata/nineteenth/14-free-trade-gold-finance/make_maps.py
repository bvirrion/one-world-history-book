"""Chapter 14 of Book 6: the world, for the years in which currencies were tied to gold."""
from atlas import Map

if __name__ == "__main__":
    Map(-125, 155, -40, 66, width=15).land().lakes().save(__file__, "gold")
