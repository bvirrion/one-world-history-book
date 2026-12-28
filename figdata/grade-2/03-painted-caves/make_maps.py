"""World map with the painted places."""
from atlas import Map

if __name__ == "__main__":
    Map(-125, 158, -57, 72, width=14.8).land().save(__file__, "caves")
