"""Maps of chapter 32: the main sites of the Manhattan Project; the V-2 between factory, launching area and targets (coast and rivers only)."""
from atlas import Map

if __name__ == "__main__":
    Map(-126, -66, 24, 52, width=13).land().rivers().save(__file__, "sites")
    m = Map(-3, 25, 48.5, 56, width=14).land().rivers()
    m.save(__file__, "rockets")
