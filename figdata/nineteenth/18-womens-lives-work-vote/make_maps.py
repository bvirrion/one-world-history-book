"""Chapter 18 of Book 6: where women could vote in national or state elections by 1914 (places, no borders)."""
from atlas import Map

if __name__ == "__main__":
    Map(-130, 180, -50, 72, width=15).land().lakes().save(__file__, "vote")
