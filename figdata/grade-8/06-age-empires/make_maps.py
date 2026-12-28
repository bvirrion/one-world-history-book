"""Chapter 46 of Book 1: the overseas and land empires of 1913 in Africa and Asia (Cliopatria)."""
from atlas import Map

POWERS = {"British Colonial Empire": "mapA", "British Africa": "mapA", "British Raj": "mapA", "British Gold Coast": "mapA", "British Empire": "mapA",
          "Trucial States": "mapA", "Commonwealth of Australia": "mapA",
          "French Africa": "mapB", "French Indochina": "mapB", "German Africa": "mapC", "German Empire": "mapC", "Sultanate of Aceh": "mapF", "Portuguese Republic": "mapD",
          "Dutch East Indies": "mapF", "Belgian Congo": "mapF", "Italian Africa": "mapG", "(Spanish Empire)": "mapG",
          "Russian Empire": "mapE", "Empire of Japan": "mapH", "United States of America": "mapH"}

if __name__ == "__main__":
    m = Map(-20, 150, -36, 62, width=16.2).land()
    for name, colour in POWERS.items():
        m.polity(name, 1913, colour)
    # The data set leaves the south-east of Angola blank (border with Barotseland settled by the award of 1905).
    m.area([(17.9, -13.3), (22.2, -13.3), (22.2, -17.5), (17.9, -17.5)], "mapD")
    m.lakes()
    m.scalebar(2000, "sw")
    m.save(__file__, "empires-1913")
