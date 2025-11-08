from typing import List, Dict
import json
import random

from config import GOLDEN_SET_PATH, log


def load_golden_set() -> List[Dict]:
    try:
        with open(GOLDEN_SET_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        log(f"no golden set at {GOLDEN_SET_PATH}")
        return []


def sample_golden(n: int = 10) -> List[Dict]:
    rows = load_golden_set()
    if not rows:
        return []
    if n >= len(rows):
        return rows
    return random.sample(rows, n)
