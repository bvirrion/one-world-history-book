"""Forms of rule in Latin America in 1977: the classification of the chapter's chart, Cuba and the new Caribbean states added."""
from atlas import Map

OFFICERS = ["Argentine Republic", "Bolivia", "Federated Republic of Brazil", "Republic of Chile", "Republic of El Salvador", "Republic of Ecuador",
            "Guatemala", "Honduras", "Republic of Panama", "Paraguay", "Republic of Peru", "Oriental Republic of Uruguay",
            "Republic of Nicaragua", "Republic of Haiti", "Dominican Republic"]
ELECTED = ["Republic of Colombia", "Republic of Costa Rica", "Venezuela"]
ISLANDS = ["Jamaica", "Republic of Trinidad and Tobago", "Commonwealth of The Bahamas"]

if __name__ == "__main__":
    m = Map(-118, -33, -56, 33, width=10.5).land()
    for names, colour in ((OFFICERS, "mapB"), (["Mexico"], "mapE"), (["Communist Cuba"], "mapA"), (ELECTED, "mapC"), (ISLANDS, "mapF")):
        for n in names:
            m.polity(n, 1977, colour, 0.6)
    m.scalebar(1000).save(__file__, "rule1977")
