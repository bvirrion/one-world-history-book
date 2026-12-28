"""Chart of chapter 2: total output of the United States, the Soviet Union and China, 1950-1989 (Maddison)."""
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = maddison(["USA", "SUN", "CHN"], since=1950, until=1989)
    d["gdp"] = d.gdppc * d["pop"] / 1e9      # Maddison gives the population in thousands: thousand million -> million million dollars
    w = d.pivot(index="year", columns="iso3", values="gdp").reset_index()
    w["ratio"] = 100 * w.SUN / w.USA
    write_table(w, __file__, "gdp")
