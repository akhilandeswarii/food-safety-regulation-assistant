from retrieval.contract import RetrievalResult

def grade_evidence(results: list[RetrievalResult], min_score: float = 0.5) -> str:
    if not results:
        return "abstain"
    top = results[0]
    text = top.text.lower()
    has_unit = any(u in text for u in ["mg/kg", "ppm", "mg/l", "ug/kg", "ppb"])
    if top.score >= min_score and has_unit:
        return "answer"
    if top.score >= 0.3:
        return "retry_fallback"
    return "abstain"

if __name__ == "__main__":
    good = [RetrievalResult("c1", "Max limit is 5 mg/kg.", 0.92, "Doc A", 12)]
    weak = [RetrievalResult("c2", "Substance X is mentioned here.", 0.40, "Doc B", 3)]
    print("Good evidence ->", grade_evidence(good))
    print("Weak evidence ->", grade_evidence(weak))
    print("Empty evidence ->", grade_evidence([]))
