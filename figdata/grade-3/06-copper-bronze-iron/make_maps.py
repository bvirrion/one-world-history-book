"""Copper, tin and early iron from Britain to India, for grade 3."""
from atlas import Map

if __name__ == "__main__":
    Map(-12, 92, 3, 57, width=13.4).land().lakes().rivers().save(__file__, "metals")
