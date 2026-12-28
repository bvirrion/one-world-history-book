"""Chapter 28 of Book 6: the Atlantic of the patrols and the courts. No borders; places are named in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-92, 46, -36, 57, width=12.6).land().lakes().rivers(["Niger", "Congo", "Amazon", "Mississippi"])
    m.scalebar(2000)
    m.save(__file__, "atlantic1808")
