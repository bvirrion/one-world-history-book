"""Paper money against rice, 1376-1426; customs of Yuegang, 1575-1615; lengths of ships."""
from cited import load_cited
from figout import write_table


def note_rice():
    return load_cited(__file__, "note_rice").drop(columns=["ledger"])


def yuegang():
    d = load_cited(__file__, "yuegang").drop(columns=["ledger"])
    d.insert(0, "row", range(1, len(d) + 1))
    d["thousand"] = d.taels / 1000
    return d


def ship_lengths():
    d = load_cited(__file__, "ship_lengths").drop(columns=["ledger", "name"])
    d.insert(0, "row", range(len(d), 0, -1))
    return d


if __name__ == "__main__":
    write_table(note_rice(), __file__, "note_rice")
    write_table(yuegang(), __file__, "yuegang")
    write_table(ship_lengths(), __file__, "ship_lengths")
