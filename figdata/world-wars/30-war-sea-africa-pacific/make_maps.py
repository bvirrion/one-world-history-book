"""Maps of chapter 30: the North Atlantic, the Mediterranean and North Africa, the Pacific in 1943 (Cliopatria for Japan)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-80, 20, 30, 70, width=12.2).land()
    # the zone out of reach of aircraft based on land, spring 1943: drawn by the author after Roskill, vol. II, chapter 14
    m.area([(-45, 58), (-30, 59.5), (-22, 55), (-22, 47), (-28, 41), (-40, 40), (-47, 45), (-48, 52)], "mapE")
    m.scalebar(1000)
    m.save(__file__, "atlantic")
    m = Map(-10, 46, 24, 47, width=12.4).land().rivers(["Nile"])
    m.scalebar(500)
    m.save(__file__, "mediterranean")
    m = Map(92, 212, -22, 56, width=12.4).land()
    m.polity("Empire of Japan", 1943, "mapB")
    m.scalebar(2000)
    m.save(__file__, "pacific1943")
