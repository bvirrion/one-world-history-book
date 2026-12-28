"""World map with the camps of the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-125, 155, -38, 68, width=14.8).land().save(__file__, "camps")
