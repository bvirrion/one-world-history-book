"""Maps of chapter 21: the main armies of 1926 and the Northern Expedition (no borders: names only); the soviets, the Long March and
the states of 1935 (Cliopatria). Cliopatria keeps the soviets of 1932-35 on its 1935 map."""
from atlas import Map

if __name__ == "__main__":
    m = Map(97, 131, 19.5, 46, width=12.6).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.scalebar(500)
    m.save(__file__, "armies1926")
    m = Map(98, 131, 20, 45, width=11.2).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Republic of China", 1935, "mapE").polity("Empire of Japan", 1935, "mapB").polity("Communist Party of China", 1935, "mapC")
    m.scalebar(500)
    m.save(__file__, "march1935")
