"""Currencies at the end of 1934 in three groups: the map of Book 7, chapter 11 (Ellison, Lee and O'Rourke 2020, table 2; League of Nations 1932)."""
from atlas import Map

GROUPS = {
    "mapB": ["United Kingdom", "British Raj", "Commonwealth of Australia", "South Africa", "Canada", "British Africa", "British Gold Coast",
             "British Colonial Empire", "Irish Free State", "Kingdom of Egypt", "Kingdom of Sweden", "Kingdom of Norway", "Republic of Finland",
             "Republic of Peru", "Kingdom of Thailand", "United States of America"],
    "mapA": ["French Third Republic", "French Africa", "French Indochina", "Netherlands", "Dutch East Indies", "Swiss Confederation",
             "Kingdom of Belgium", "Belgian Congo", "Second Polish Republic"],
    "mapC": ["Weimar Republic", "Republic of Austria", "Kingdom of Hungary", "Czechoslovakia", "Kingdom of Bulgaria", "Kingdom of Romania",
             "Kingdom of Italy", "Denmark", "Estonia", "Empire of Japan", "Argentine Republic", "Unitary State of Brazil", "Republic of Chile"],
}

if __name__ == "__main__":
    m = Map(-170, 180, -56, 75, width=15).land()
    for colour, names in GROUPS.items():
        for n in names:
            m.polity(n, 1934, colour, 0.6)
    m.save(__file__, "money1934")
