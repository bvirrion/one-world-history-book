"""Book 9 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# method words that every chapter uses in their everyday sense; they link inside their own chapter only.
STOP = {"sample", "Sample", "samples", "Samples", "Annals", "abstract", "Abstract", "abstracts", "Abstracts", "argument", "Argument", "arguments", "Arguments", "objection", "Objection", "objections", "Objections", "assessment", "Assessment", "assessments", "Assessments", "baseline", "Baseline", "baselines", "Baselines", "biased", "Biased", "biaseds", "Biaseds", "bilingual", "Bilingual", "bilinguals", "Bilinguals", "context", "Context", "contexts", "Contexts", "contingent", "Contingent", "contingents", "Contingents", "continuation", "Continuation", "continuations", "Continuations", "contraction", "Contraction", "contractions", "Contractions", "coverage", "Coverage", "coverages", "Coverages", "draft", "Draft", "drafts", "Drafts", "duty", "Duty", "duties", "Duties", "era", "Era", "eras", "Eras", "fact", "Fact", "facts", "Facts", "feedback", "Feedback", "feedbacks", "Feedbacks", "flow", "Flow", "flows", "Flows", "hand", "Hand", "hands", "Hands", "independence", "Independence", "independences", "Independences", "independent", "Independent", "independents", "Independents", "landed", "Landed", "landeds", "Landeds", "embarked", "Embarked", "embarkeds", "Embarkeds", "layer", "Layer", "layers", "Layers", "legend", "Legend", "legends", "Legends", "reverse", "Reverse", "reverses", "Reverses", "plan", "Plan", "plans", "Plans", "plateau", "Plateau", "plateaus", "Plateaus", "scale", "Scale", "scales", "Scales", "seal", "Seal", "seals", "Seals", "sealing", "Sealing", "sealings", "Sealings", "series", "Series", "specification", "Specification", "specifications", "Specifications", "staged", "Staged", "stageds", "Stageds", "staging", "Staging", "stagings", "Stagings", "stock", "Stock", "stocks", "Stocks", "suspension", "Suspension", "suspensions", "Suspensions", "testimony", "Testimony", "testimonies", "Testimonies", "trace", "Trace", "traces", "Traces", "trigger", "Trigger", "triggers", "Triggers", "die", "Die", "dies", "Dies", "appraisal", "Appraisal", "appraisals", "Appraisals", "chronicle", "Chronicle", "chronicles", "Chronicles", "intrusive", "Intrusive", "intrusives", "Intrusives", "bibliography", "Bibliography", "bibliographies", "Bibliographies", "appendix", "Appendix", "appendices", "Appendices"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"Imperial\s+Gazetteer",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
