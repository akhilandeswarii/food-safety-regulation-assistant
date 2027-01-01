import json
import time
from pathlib import Path
from agent.pipeline import run_pipeline
from ops.pii_redactor import redact_pii

TRACE_FILE = Path("ops/traces.jsonl")

def run_with_trace(query: str) -> dict:
    start = time.perf_counter()
    result = run_pipeline(query)
    latency_ms = round((time.perf_counter() - start) * 1000, 2)

    record = {
        "query": redact_pii(query),
        "route": result["route"],
        "grade": result["grade"],
        "citation_count": len(result["citations"]),
        "latency_ms": latency_ms,
    }
    TRACE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with TRACE_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return result

if __name__ == "__main__":
    print(run_with_trace("Email me at test@example.com: What is the safe limit for Substance X in Food Y?"))
    print(f"Saved redacted trace to {TRACE_FILE}")
