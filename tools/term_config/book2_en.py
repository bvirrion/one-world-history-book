"""Book 2 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter, or terms that the reader knows from Book 1.
STOP = {"soviet", "Soviet", "soviets", "Soviets", "loyalist", "Loyalist", "loyalists", "Loyalists", "academy", "Academy", "academies", "Academies", "banner", "Banner", "banners", "Banners", "bias", "Bias", "biass", "Biass", "bubble", "Bubble", "bubbles", "Bubbles", "chip", "Chip", "chips", "Chips", "confession", "Confession", "confessions", "Confessions", "domain", "Domain", "domains", "Domains", "drain", "Drain", "drains", "Drains", "experiment", "Experiment", "experiments", "Experiments", "factor", "Factor", "factors", "Factors", "factory", "Factory", "factories", "Factories", "index", "Index", "indexs", "Indexs", "interest", "Interest", "interests", "Interests", "left", "Left", "lefts", "Lefts", "mission", "Mission", "missions", "Missions", "monopoly", "Monopoly", "monopolies", "Monopolies", "orbit", "Orbit", "orbits", "Orbits", "partition", "Partition", "partitions", "Partitions", "queue", "Queue", "queues", "Queues", "reserve", "Reserve", "reserves", "Reserves", "reservation", "Reservation", "reservations", "Reservations", "resistance", "Resistance", "resistances", "Resistances", "share", "Share", "shares", "Shares", "source", "Source", "sources", "Sources", "slave", "Slave", "slaves", "Slaves", "famine", "Famine", "famines", "Famines", "transformer", "Transformer", "transformers", "Transformers", "yield", "Yield", "yields", "Yields", "hypothesis", "Hypothesis", "hypotheses", "Hypotheses", "collaboration", "Collaboration", "collaborations", "Collaborations", "tribute", "Tribute", "tributes", "Tributes", "examination", "Examination", "examinations", "Examinations", "corroboration", "Corroboration", "corroborations", "Corroborations", "provenance", "Provenance", "provenances", "Provenances", "serf", "Serf", "serfs", "Serfs", "attrition", "Attrition", "attritions", "Attritions", "refugee", "Refugee", "refugees", "Refugees", "emancipation", "Emancipation", "emancipations", "Emancipations"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
AMBIG_POLICY = "nearest-preceding"
EXTRA_PROTECT = [
    r" at \([-0-9.]+,[-0-9.]+\) \{[^{}]*\}",
    r"\\[a-zA-Z]+\{-?[0-9.]+\}\{-?[0-9.]+\}(?:\{[^{}]*\})+",  # map labels: the position word "left" is not a term
    r"``quarantine''",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
