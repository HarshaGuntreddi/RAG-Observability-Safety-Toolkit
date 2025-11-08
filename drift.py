# dummy drift hooks
# idea: track metric snapshots so you see behavior over time

from typing import Dict, List
import random


def compute_dummy_embedding_shift() -> float:
    # placeholder, plug real distribution compare here
    return round(random.random(), 4)


def get_drift_report() -> Dict:
    return {
        "embedding_shift": compute_dummy_embedding_shift(),
        "note": "wire this to your real embedding / latency / prompt drift data",
    }
