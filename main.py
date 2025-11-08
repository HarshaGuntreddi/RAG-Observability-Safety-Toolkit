from typing import Optional, List, Any

from fastapi import FastAPI
from pydantic import BaseModel

from config import (
    ENABLE_SAFETY,
    ENABLE_SCHEMA_VALIDATION,
    ENABLE_RAGAS,
    ENABLE_DRIFT_MONITOR,
    log,
)
from otel import setup_tracing, setup_metrics, get_tracer, get_meter
from safety import run_safety_checks
from schema_validation import validate_payload
from drift import get_drift_report
from goldenset import sample_golden
from rag_eval import run_ragas_eval


class SafetyRequest(BaseModel):
    text: str


class SafetyResponse(BaseModel):
    flagged: bool
    toxicity_hits: List[str]
    pii_hits: List[str]


class SchemaRequest(BaseModel):
    payload: Any


class SchemaResponse(BaseModel):
    ok: bool
    error: str = ""


class DriftResponse(BaseModel):
    embedding_shift: float
    note: str


class GoldenSampleResponse(BaseModel):
    items: List[dict]


class EvalRequest(BaseModel):
    # golden rows source: from /golden/sample or your own
    golden: List[dict]
    predictions: List[str]


class EvalResponse(BaseModel):
    ok: bool
    metrics: dict = {}
    reason: str = ""


app = FastAPI(title="rag-observability-safety-toolkit", version="0.1.0")
tracer = None
meter = None


@app.on_event("startup")
def startup():
    global tracer, meter
    setup_tracing()
    setup_metrics()
    tracer = get_tracer()
    meter = get_meter()
    log("startup ok")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/safety/check", response_model=SafetyResponse)
def safety_check(body: SafetyRequest):
    if not ENABLE_SAFETY:
        return SafetyResponse(flagged=False, toxicity_hits=[], pii_hits=[])

    with tracer.start_as_current_span("safety.check"):
        res = run_safety_checks(body.text)
    return SafetyResponse(**res)


@app.post("/schema/validate", response_model=SchemaResponse)
def schema_check(body: SchemaRequest):
    if not ENABLE_SCHEMA_VALIDATION:
        return SchemaResponse(ok=True, error="")

    with tracer.start_as_current_span("schema.validate"):
        ok, err = validate_payload(body.payload)
    return SchemaResponse(ok=ok, error=err or "")


@app.get("/drift/report", response_model=DriftResponse)
def drift_report():
    if not ENABLE_DRIFT_MONITOR:
        return DriftResponse(embedding_shift=0.0, note="drift monitor disabled")

    with tracer.start_as_current_span("drift.report"):
        info = get_drift_report()
    return DriftResponse(**info)


@app.get("/golden/sample", response_model=GoldenSampleResponse)
def golden_sample(n: int = 10):
    with tracer.start_as_current_span("golden.sample"):
        items = sample_golden(n=n)
    return GoldenSampleResponse(items=items)


@app.post("/eval/run", response_model=EvalResponse)
def eval_run(body: EvalRequest):
    if not ENABLE_RAGAS:
        return EvalResponse(ok=False, reason="ragas disabled in config")

    with tracer.start_as_current_span("eval.run"):
        res = run_ragas_eval(body.golden, body.predictions)
    if not res.get("ok"):
        return EvalResponse(ok=False, reason=res.get("reason", ""))
    return EvalResponse(ok=True, metrics=res.get("metrics", {}))
