"""Bengal and its neighbours in 1765, the year of the diwani."""
from atlas import Map

if __name__ == "__main__":
    m = Map(79.5, 93.5, 19.6, 28.6, width=14.4).land()
    for name, c in [("British East India Company", "mapA"), ("Nawab of Awadh", "mapB"), ("Mughal Empire", "mapC"),
                    ("Maratha Empire", "mapD"), ("Gorkha Kingdom", "mapE"), ("Kingdom of Bhutan", "mapE")]:
        m.polity(name, 1765, c)
    m.scalebar(200, corner="se")
    m.save(__file__, "bengal1765")
