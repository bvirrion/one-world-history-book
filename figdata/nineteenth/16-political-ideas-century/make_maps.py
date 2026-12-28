"""Chapter 16 of Book 6: who voted for the lower house of parliament in Europe, about 1914."""
from atlas import Map

Y = 1914
EQUAL = ["French Third Republic", "Swiss Confederation", "German Empire", "Kingdom of Spain", "Kingdom of Norway",
         "Kingdom of Sweden", "Denmark", "Kingdom of Greece", "Kingdom of Bulgaria"]
WEIGHTED = ["Kingdom of Belgium", "Russian Empire", "Kingdom of Romania"]
SOME = ["United Kingdom", "Netherlands", "Kingdom of Serbia"]

if __name__ == "__main__":
    m = Map(-11, 42, 35.5, 64, width=13).land()
    for names, colour in ((EQUAL, "mapA"), (WEIGHTED, "mapC"), (SOME, "mapB"), (["Austria-Hungary", "Kingdom of Italy"], "mapE")):
        for n in names:
            m.polity(n, Y, colour)
    m.lakes().save(__file__, "vote")
