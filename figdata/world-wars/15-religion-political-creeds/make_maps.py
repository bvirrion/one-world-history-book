"""States of Europe and the Middle East by what their constitution or law says about religion, about 1937 (ledger war:church-state-map)."""
from atlas import Map

ONE = [("Kingdom of Italy", 1937), ("Kingdom of Norway", 1937), ("Kingdom of Greece", 1937), ("Kingdom of Romania", 1937), ("Second Polish Republic", 1937),
       ("Irish Free State", 1937), ("Kingdom of Egypt", 1937), ("Kingdom of Iraq", 1937)]
NONE = [("Weimar Republic", 1935), ("Second Spanish Republic", 1935), ("French Third Republic", 1937), ("Republic of Turkey", 1937)]
AGAINST = [("Union of Soviet Socialist Republics", 1937)]

if __name__ == "__main__":
    m = Map(-12, 62, 24, 66, width=14.5).land()
    for n, y in ONE:
        m.polity(n, y, "mapB", 0.55)
    for n, y in NONE:
        m.polity(n, y, "mapA", 0.5)
    for n, y in AGAINST:
        m.polity(n, y, "mapE", 0.5)
    m.save(__file__, "states")
