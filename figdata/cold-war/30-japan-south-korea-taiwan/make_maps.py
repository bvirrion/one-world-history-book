"""East Asia in 1965: Japan, South Korea, Taiwan, and their neighbours in pale colours."""
from atlas import Map

if __name__ == "__main__":
    m = Map(118, 146, 21, 46, width=8.0).land()
    m.polity("Japan", 1965, "mapA", 0.6)
    m.polity("Republic of Korea", 1965, "mapB", 0.6)
    m.polity("Republic of China", 1965, "mapE", 0.6)
    m.scalebar(500, corner="se")
    m.save(__file__, "eastasia1965")
