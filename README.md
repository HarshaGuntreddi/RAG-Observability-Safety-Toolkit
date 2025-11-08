# rag-observability-safety-toolkit

small focused toolkit

for watching your rag system  
not just answers but behavior

what it is about

- one place to run evals on your rag answers
- ragas based scoring over your golden / sampled data
- golden set sampler so you can track quality over time
- safety checks for toxicity + pii style issues
- schema validation so rag output matches contracts
- drift hooks so you notice when data / embeddings shift
- opentelemetry traces + metrics so you can send it all to grafana

tech stack hint

- python
- fastapi
- ragas
- pydantic
- opentelemetry sdk + otlp exporter
- prometheus style metrics option
- simple json golden sets
