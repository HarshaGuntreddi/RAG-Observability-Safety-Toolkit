# simple wrapper around ragas so you can call it from api

from typing import Dict, List

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import answer_relevance, context_precision, context_recall

from config import log


def run_ragas_eval(golden_rows: List[Dict], predictions: List[str]) -> Dict:
    if not golden_rows or not predictions or len(golden_rows) != len(predictions):
        return {
            "ok": False,
            "reason": "mismatch golden vs predictions",
        }

    data = {
        "question": [r["question"] for r in golden_rows],
        "answer": predictions,
        "contexts": [r.get("contexts", []) for r in golden_rows],
        "ground_truth": [r.get("ground_truth", r.get("answer", "")) for r in golden_rows],
    }

    ds = Dataset.from_dict(data)

    log("running ragas eval")
    res = evaluate(
        ds,
        metrics=[answer_relevance, context_precision, context_recall],
    )

    # convert to simple dict
    scores = {k: float(v) for k, v in res.items()}

    return {
        "ok": True,
        "metrics": scores,
    }
