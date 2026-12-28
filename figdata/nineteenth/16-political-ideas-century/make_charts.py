"""Chapter 16 of Book 6: votes for the parties of the Reichstag."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "reichstag").drop(columns="ledger"), __file__, "reichstag")
