"""Ships of the line of Britain, France and Spain (Mahan 1890, after Campbell for 1744 and 1747)."""
from cited import load_cited
from figout import write_table


def ships():
    return load_cited(__file__, "ships").drop(columns=["ledger"])


if __name__ == "__main__":
    write_table(ships(), __file__, "ships")
