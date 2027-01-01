def route_question(query: str) -> str:
    q = query.lower().strip()
    if len(q.split()) < 4 or ("limit" in q and "in " not in q and "for " not in q):
        return "clarify_or_abstain"
    if any(word in q for word in ["which", "categories", "supersede", "amend", "compare", "differ"]):
        return "graph_multi_rule"
    return "exact_limit"

if __name__ == "__main__":
    samples = [
        "What is the safe limit for Substance X in Food Y?",
        "Which food categories allow sodium benzoate?",
        "What is the limit?",
    ]
    for s in samples:
        print(f"{s} -> {route_question(s)}")
