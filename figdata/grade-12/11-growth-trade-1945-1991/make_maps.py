"""Map of chapter 39: members of the GATT at the end of 1991, by the date of signature.

Dates: World Trade Organization, "The 128 countries that had signed GATT by 1994" (row g12:gr-gatt). Czechoslovakia was a founder (its two
successors stand in the list). Cliopatria's "Romania", "Hungary" etc. are the states of 1991. Islands too small to see are left out."""
from atlas import Map

FIRST = ["United States of America", "Canada", "Commonwealth of Australia", "New Zealand", "United Kingdom", "French Fifth Republic", "Netherlands",
         "Kingdom of Belgium", "Kingdom of Norway", "Communist Cuba", "Republic of Brazil", "Republic of India",
         "Islamic Republic of Pakistan", "People's Republic of Bangladesh", "Sri Lanka", "Union of Myanmar", "South Africa", "Republic of Zimbabwe"]
LATER = ["Republic of Chile", "Denmark", "Republic of Finland", "Third Hellenic Republic", "Republic of Haiti", "Republic of Indonesia",
         "Republic of Italy", "Republic of Nicaragua", "Dominican Republic", "Kingdom of Sweden", "Second Republic of Austria",
         "Federated Republic of Germany", "Republic of Peru", "Republic of Turkey", "Oriental Republic of Uruguay", "Japan", "Ghana", "Malaysia",
         "Federal Republic of Nigeria", "Sierra Leone", "Tanzania", "Portugal", "State of Israel", "Republic of Uganda", "Republic of Benin",
         "Burkina Faso", "Republic of Cameroon", "Central African Republic", "Republic of Chad", "Republic of the Congo", "Gabon",
         "State of Kuwait", "Kingdom of Spain", "Republic of Cyprus", "Republic of Senegal", "Madagascar", "Mauritania", "Republic of Côte d'Ivoire",
         "Republic of the Niger", "Jamaica", "Republic of Kenya", "Togo", "Malawi", "Republic of The Gambia", "Republic of Burundi",
         "Republic of Rwanda", "Guyana", "Socialist Federal Republic of Yugoslavia", "Swiss Confederation", "Argentine Republic",
         "Republic of Korea", "Republic of Poland", "Éire", "Republic of Iceland", "Arab Republic of Egypt", "Zaire", "Romania", "Hungary",
         "Republic of Suriname", "Republic of the Philippines", "Republic of Colombia", "Zambia", "Kingdom of Thailand", "Belize", "Mexico",
         "Republic of Botswana", "Morocco", "Lesotho", "Republic of Tunisia", "Venezuela", "Bolivia", "Republic of Costa Rica",
         "Guatemala"]

if __name__ == "__main__":
    m = Map(-125, 180, -48, 72, width=15).land()
    for s in FIRST:
        m.polity(s, 1991, "mapB", opacity=0.75)
    m.polity("Czechoslovakia", 1968, "mapB", opacity=0.75)     # a founder; the atlas has no row for 1991, the borders were the same
    for s in LATER:
        m.polity(s, 1991, "mapB", opacity=0.3)
    m.polity("Republic of El Salvador", 1977, "mapB", opacity=0.3)     # no row for 1991; signed in May 1991
    m.lakes().save(__file__, "gatt1991")
