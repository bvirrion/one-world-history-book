"""Map of chapter 8: eastern China, places named in the chapter (no province borders in the atlas)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(96, 126, 19, 43, width=13).land()
    m.polity("People's Republic of China", 1957, "mapA", opacity=0.3)
    m.lakes().rivers(["Yellow River", "Yangtze"]).scalebar(400, corner="se").save(__file__, "places")
