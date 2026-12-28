"""Map of chapter 37: colonies, protectorates and mandates of 1943 in Africa and southern Asia by date of independence.

States as they were in 1991, approximate borders. Bangladesh is counted with Pakistan (1947)."""
import atlas
from atlas import Map

whole = atlas.polity


def parts(name, year):
    """Malaya was independent in 1957; Sarawak and Sabah left British rule in 1963 with Malaysia."""
    if name in ("Malaya", "North Borneo"):
        return [q for q in whole("Malaysia", year) if (min(p[0] for p in q[0]) > 107) == (name == "North Borneo")]
    return whole(name, year)


atlas.polity = parts

M = {
    "mapB": ["Republic of India", "Islamic Republic of Pakistan", "People's Republic of Bangladesh", "Union of Myanmar", "Sri Lanka",
             "Republic of Indonesia", "Republic of the Philippines", "Syrian Arab Republic", "Lebanon", "Kingdom of Jordan",
             "State of Israel"],
    "mapA": ["Great Socialist People's Libyan Arab Jamahiriya", "Morocco", "Republic of Tunisia", "Republic of Sudan", "Ghana", "Guinea",
             "Socialist Republic of Vietnam", "Communist Laos", "People's Republic of Kampuchea", "Malaya"],
    "mapC": ["People's Democratic Republic of Algeria", "Zaire", "Republic of Chad", "Republic of Mali", "Republic of the Niger", "Mauritania",
             "Federal Republic of Nigeria", "Tanzania", "Zambia", "Federal Republic of Somalia", "Central African Republic", "Madagascar",
             "Republic of Kenya", "Republic of Botswana", "Republic of Cameroon", "Republic of the Congo", "Republic of Côte d'Ivoire",
             "Burkina Faso", "Gabon", "Republic of Uganda", "Republic of Senegal", "Republic of Benin", "Malawi", "Sierra Leone", "Togo",
             "Lesotho", "Eswatini", "Republic of Rwanda", "Republic of Burundi", "Equatorial Guinea", "Republic of The Gambia",
             "State of Kuwait", "North Borneo"],
    "mapE": ["People's Republic of Angola", "Mozambique", "Republic of Guinea-Bissau", "Namibia", "Republic of Zimbabwe",
             "Republic of Djibouti", "United Arab Emirates", "State of Qatar"],
}

if __name__ == "__main__":
    m = Map(-19, 129, -35.5, 38, width=14).land()
    for colour, names in M.items():
        for n in names:
            m.polity(n, 1991, colour, opacity=0.6)
    m.scalebar(2000, corner="se").save(__file__, "independence")
