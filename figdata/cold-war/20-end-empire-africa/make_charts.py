"""African members of the United Nations at the end of each year (own count from the dates of admission)."""
import pandas as pd
from figout import write_table

# Date of admission of the African states of today: https://www.un.org/en/about-us/member-states (opened 2026-12-24)
ADMITTED = {
    1945: ["Egypt", "Ethiopia", "Liberia", "South Africa"], 1955: ["Libya"], 1956: ["Morocco", "Sudan", "Tunisia"], 1957: ["Ghana"],
    1958: ["Guinea"],
    1960: ["Benin", "Burkina Faso", "Cameroon", "Central African Republic", "Chad", "Congo", "Côte d'Ivoire", "DR Congo", "Gabon",
           "Madagascar", "Mali", "Niger", "Nigeria", "Senegal", "Somalia", "Togo"],
    1961: ["Mauritania", "Sierra Leone", "Tanzania"], 1962: ["Algeria", "Burundi", "Rwanda", "Uganda"], 1963: ["Kenya"],
    1964: ["Malawi", "Zambia"], 1965: ["Gambia"], 1966: ["Botswana", "Lesotho"], 1968: ["Equatorial Guinea", "Eswatini", "Mauritius"],
    1974: ["Guinea-Bissau"], 1975: ["Cabo Verde", "Comoros", "Mozambique", "Sao Tome and Principe"], 1976: ["Angola", "Seychelles"],
    1977: ["Djibouti"], 1980: ["Zimbabwe"], 1990: ["Namibia"],
}


def members():
    total, rows = 0, []
    for y in range(1945, 1992):
        total += len(ADMITTED.get(y, []))
        rows.append((y, total))
    return pd.DataFrame(rows, columns=["year", "members"])


if __name__ == "__main__":
    write_table(members(), __file__, "members")
