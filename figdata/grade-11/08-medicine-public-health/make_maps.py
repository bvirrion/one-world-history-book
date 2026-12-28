"""Chapter 22 of Book 2: the seas crossed by the vaccine, 1803-1807, from the coast of China eastwards to Europe."""
from atlas import Map

if __name__ == "__main__":
    Map(103, 375, -20, 52, width=15).land().save(__file__, "vaccine")
