import os
from dotenv import load_dotenv

load_dotenv()

SERVICE_NAME = os.getenv("OTEL_SERVICE_NAME", "rag-observability-safety")
OTEL_EXPORTER_OTLP_ENDPOINT = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4317")

GOLDEN_SET_PATH = os.getenv("GOLDEN_SET_PATH", "golden_set.example.json")

ENABLE_SAFETY = os.getenv("ENABLE_SAFETY", "true").lower() == "true"
ENABLE_SCHEMA_VALIDATION = os.getenv("ENABLE_SCHEMA_VALIDATION", "true").lower() == "true"
ENABLE_RAGAS = os.getenv("ENABLE_RAGAS", "true").lower() == "true"
ENABLE_DRIFT_MONITOR = os.getenv("ENABLE_DRIFT_MONITOR", "true").lower() == "true"


def log(msg: str):
    print(msg, flush=True)
