"""Book 1 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: children meet them on every page.
STOP = {"Archaeologist", "Archaeologists", "BC", "Band", "Bands", "Bank", "Banks", "Bc", "Canal", "Canals", "Centuries", "Century", "Charcoal", "Cities", "City", "Drain", "Drains", "Emperor", "Emperors", "Experiment", "Experiments", "Factories", "Factory", "Farmer", "Farmers", "Flint", "Flints", "Flour", "Front", "Fronts", "Generation", "Generations", "Gospel", "Granary", "Harvest", "Harvests", "Hearth", "Historian", "Historians", "Law", "Laws", "Mill", "Mills", "Nation", "Nations", "Ore", "Ores", "Philosophy", "Plague", "Proof", "Proofs", "Queue", "Queues", "Railway", "Railways", "Revolution", "Revolutions", "Sail", "Sails", "Seal", "Seals", "Share", "Shares", "Smith", "Smiths", "Source", "Sources", "Tax", "Taxes", "Timeline", "Wage", "Wages", "archaeologist", "archaeologists", "band", "bands", "bank", "banks", "bc", "canal", "canals", "centuries", "century", "charcoal", "cities", "city", "drain", "drains", "emperor", "emperors", "experiment", "experiments", "factories", "factory", "farmer", "farmers", "flint", "flints", "flour", "front", "fronts", "generation", "generations", "gospel", "granary", "harvest", "harvests", "hearth", "historian", "historians", "law", "laws", "mill", "mills", "nation", "nations", "ore", "ores", "philosophy", "plague", "proof", "proofs", "queue", "queues", "railway", "railways", "revolution", "revolutions", "sail", "sails", "seal", "seals", "share", "shares", "smith", "smiths", "source", "sources", "tax", "taxes", "timeline", "wage", "wages"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
AMBIG_POLICY = "nearest-preceding"
EXTRA_PROTECT = [
    r"Adam\s+Smith", r"(?:World|West)\s+Bank", r"(?:United|League\s+of)\s+Nations", r"Edict\s+of\s+Nantes",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
