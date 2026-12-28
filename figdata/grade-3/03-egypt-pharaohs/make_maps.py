"""The Nile from Kerma to the sea with the places of the chapter; no borders."""
from atlas import Map

if __name__ == "__main__":
    Map(24.5, 38.5, 18.6, 32.6, width=8.4).land().lakes().rivers().scalebar(200).save(__file__, "nile")
