"""Chart of chapter 33: land given to religion at Pagan by 1300 beside the fields of lowland Upper Burma in 1888-89."""
import pandas as pd
from cited import load_cited
from figout import write_table

ACRE = 0.40468564224  # hectares

if __name__ == "__main__":
    d = load_cited(__file__, "fields").set_index("kind")["acres"] * ACRE / 1000
    write_table(pd.DataFrame({"y": [3, 2, 1], "kha": [round(d["given"]), round(d["rice"]), round(d["crops"])]}), __file__, "fields")
