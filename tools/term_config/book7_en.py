"""Book 7 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: waves of arrests and of radio, aircraft carriers beside the porters of Africa, settlers' estates, the reserve of an army.
STOP = {"wave", "Wave", "waves", "Waves", "carrier", "Carrier", "carriers", "Carriers", "occupation", "Occupation", "occupations", "Occupations", "estate", "Estate", "estates", "Estates", "reserve", "Reserve", "reserves", "Reserves", "squad", "Squad", "squads", "Squads", "depression", "Depression", "depressions", "Depressions", "whites", "Whites", "Whites", "Whites", "mandate", "Mandate", "run", "Run", "runs", "Runs", "strike", "Strike"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = {"death rate", "death rates", "Death rate", "Death rates"}  # the general rate, not the case fatality rate
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
