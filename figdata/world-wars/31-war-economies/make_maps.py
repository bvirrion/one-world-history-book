"""Map of chapter 31: the routes of Lend-Lease to the Soviet Union (coast only; the box begins in the Persian Gulf and runs east)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(38, 399, -42, 78, width=15).land()
    m.polity("Union of Soviet Socialist Republics", 1943, "mapE")
    m.save(__file__, "routes")
