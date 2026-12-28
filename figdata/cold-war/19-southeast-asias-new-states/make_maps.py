"""Southeast Asia in 1965: the states of the chapter, and the regions of the killings of 1965-66 (typed in the chapter)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(91, 142, -11.5, 24.5, width=15).land()
    m.polity("Republic of Indonesia", 1967, "mapA", 0.55).polity("Malaysia", 1967, "mapD", 0.55).polity("Kingdom of Thailand", 1965, "mapE", 0.5)
    m.polity("Republic of the Philippines", 1965, "mapC", 0.55).polity("Burma", 1965, "mapB", 0.55)
    m.scalebar(500).save(__file__, "seasia1967")
