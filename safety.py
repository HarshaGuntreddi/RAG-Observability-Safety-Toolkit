# lightweight safety hooks
# here simple keyword + length rules
# you can plug your real classifier later

from typing import Dict

TOXIC_HINTS = [
    "hate",
    "kill",
    "terrorist",
    "violence",
]

PII_HINTS = [
    "ssn",
    "aadhaar",
    "passport",
    "credit card",
]


def run_safety_checks(text: str) -> Dict:
    t = (text or "").lower()

    toxic_hits = [w for w in TOXIC_HINTS if w in t]
    pii_hits = [w for w in PII_HINTS if w in t]

    flagged = bool(toxic_hits or pii_hits)

    return {
        "flagged": flagged,
        "toxicity_hits": toxic_hits,
        "pii_hits": pii_hits,
    }
