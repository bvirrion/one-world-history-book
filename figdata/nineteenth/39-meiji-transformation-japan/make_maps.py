"""Map of chapter 39 of Book 6: Japan under the last shogun, 1866 (Cliopatria outline), with the domains and towns named in the text."""
from atlas import Map

if __name__ == "__main__":
    m = Map(126, 147, 30, 46, width=11.5).land()
    m.polity("Tokugawa Shogunate", 1866, "mapE", opacity=0.55)
    m.scalebar(300)
    m.save(__file__, "japan")
