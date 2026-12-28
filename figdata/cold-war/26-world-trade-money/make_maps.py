"""Sea trade about 1973: coast only; the ports and routes are typed in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-130, 155, -40, 65, width=15).land().save(__file__, "world1973")
