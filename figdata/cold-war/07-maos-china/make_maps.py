"""Map of chapter 7: China in 1950, with Tibet and the Republic of China (Taiwan) as separate areas."""
from atlas import Map

if __name__ == "__main__":
    m = Map(73, 136, 17, 54, width=15).land()
    m.polity("People's Republic of China", 1950, "mapA", opacity=0.42)
    m.polity("Tibet", 1950, "mapC", opacity=0.42)
    m.polity("Republic of China", 1950, "mapB", opacity=0.5)
    m.lakes().rivers(["Yellow River", "Yangtze"]).scalebar(500, corner="sw").save(__file__, "china")
