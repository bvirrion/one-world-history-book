"""Maps of chapter 28: China in 1940 and occupied Asia in 1943 (Cliopatria). Cliopatria's 'Communist Party of China' for
1938-39 (1.6 million km2) is not credible and is left out."""
from atlas import Map

if __name__ == "__main__":
    m = Map(97, 131, 19.5, 46, width=11.4).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Republic of China", 1940, "mapE").polity("Empire of Japan", 1940, "mapB")
    m.scalebar(500)
    m.save(__file__, "china1940")
    m = Map(90, 150, -11, 50, width=9.4).land().lakes()
    m.polity("Empire of Japan", 1943, "mapB").polity("Republic of China", 1943, "mapE")
    m.scalebar(1000)
    m.save(__file__, "asia1943")
