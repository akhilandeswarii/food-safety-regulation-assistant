# Food-Safety Regulation Assistant

- **Agentic Engineer:** Router, CRAG Grader, Pipeline, Citations, API, Observability, Deployment
- **Retrieval Engineer:** Parsing, Chunking, Hybrid Search (BM25 + Dense + Reranker), GraphRAG

## Quick Start Commands
`powershell
python -m eval.test_hello_agent
python -m eval.test_pipeline
python -m eval.run_eval
python -m ops.trace_logger
python -m ops.pii_redactor
python -m agent.api


@"
# Food-Safety Regulation Assistant

- **Agentic Engineer:** Router, CRAG Grader, Pipeline, Citations, API, Observability, Deployment
- **Retrieval Engineer:** Parsing, Chunking, Hybrid Search (BM25 + Dense + Reranker), GraphRAG

## Quick Start Commands
- python -m eval.test_hello_agent
- python -m eval.test_pipeline
- python -m eval.run_eval
- python -m ops.trace_logger
- python -m ops.pii_redactor
- python -m agent.api

## Key Folders
- agent/: Router (router.py), CRAG grader (grader.py), pipeline (pipeline.py), starter agent (hello_agent.py), and /ask API (api.py)
- retrieval/: Shared RetrievalResult contract and structured mock (contract.py)
- eval/: 30 gold test questions (starter_questions.md), automated tests, and baseline runner (run_eval.py)
- ops/: JSONL trace logger (trace_logger.py) and PII redactor (pii_redactor.py)
- docs/: Charter, ADR-001, data rules (DATA.md), and 10 failure modes (failures.csv)
- config/: Baseline configuration (baseline.yaml)
