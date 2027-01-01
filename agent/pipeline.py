from agent.router import route_question
from agent.grader import grade_evidence
from retrieval.contract import search_mock_structured

def run_pipeline(query: str) -> dict:
    route = route_question(query)
    if route == "clarify_or_abstain":
        return {
            "route": route,
            "grade": "abstain",
            "answer": "Abstained: Question is missing food product or substance context.",
            "citations": [],
        }

    results = search_mock_structured(query)
    grade = grade_evidence(results)

    if grade != "answer":
        return {
            "route": route,
            "grade": grade,
            "answer": "Abstained: Insufficient or unverified limit/unit evidence found.",
            "citations": [],
        }

    top = results[0]
    return {
        "route": route,
        "grade": grade,
        "answer": f"Answer: {top.text}",
        "citations": [{"chunk_id": top.chunk_id, "source": top.source, "page": top.page}],
    }

if __name__ == "__main__":
    for q in [
        "What is the safe limit for Substance X in Food Y?",
        "What is the limit?",
        "What is the limit for unknown chemical Z in milk?",
    ]:
        print(q, "->", run_pipeline(q))
