"""Western Europe and the Mediterranean, 1965: countries that recruited (A), countries of departure (B)."""
from atlas import Map

A = ["Federal Republic of Germany", "French Fifth Republic", "United Kingdom"]
B = ["Republic of Italy", "Francoist Spain", "Estado Novo", "Kingdom of Greece", "Republic of Turkey",
     "Socialist Federal Republic of Yugoslavia", "Morocco", "People's Democratic Republic of Algeria", "Republic of Tunisia", "Éire"]

if __name__ == "__main__":
    m = Map(-13, 42, 31, 58, width=13).land()
    for n in A:
        m.polity(n, 1965, "mapA", 0.55)
    for n in B:
        m.polity(n, 1965, "mapB", 0.45)
    m.save(__file__, "recruit1965")
