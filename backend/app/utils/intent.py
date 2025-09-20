from typing import Dict, Optional


NEC_KEYWORDS = [
    "nec", "national electrical code", "article", "conductors", "grounding", "bonding",
]
WATTMONK_KEYWORDS = [
    "wattmonk", "company policy", "internal", "sop", "process", "guideline",
]


def classify_intent(query: str, preference: Optional[str] = None) -> Dict[str, Optional[str]]:
    label = "general"
    namespace = None
    query_l = query.lower()

    if preference:
        pref = preference.lower()
        if pref.startswith("nec"):
            label = "NEC"
            namespace = "nec"
        elif pref.startswith("watt"):
            label = "Wattmonk"
            namespace = "wattmonk"
        else:
            label = "general"
            namespace = "general"
        return {"label": label, "namespace": namespace, "filter": None}

    if any(k in query_l for k in NEC_KEYWORDS):
        label = "NEC"
        namespace = "nec"
    elif any(k in query_l for k in WATTMONK_KEYWORDS):
        label = "Wattmonk"
        namespace = "wattmonk"
    else:
        label = "general"
        namespace = "general"

    return {"label": label, "namespace": namespace, "filter": None}


