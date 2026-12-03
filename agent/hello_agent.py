def search_mock(query: str) -> str | None:
    q = query.lower()
    if "substance x" in q and "food y" in q:
        return "Sample rule: Maximum limit for Substance X in Food Y is 5 mg/kg (Source: Sample Doc, p. 12)."
    return None

def answer_question(query: str) -> str:
    evidence = search_mock(query)
    if not evidence:
        return f"Question: {query}\nAbstained: No verified limit or unit evidence found. Please check the official regulation directly rather than guessing."
    return f"Question: {query}\nAnswer: {evidence}\nCheck: Always verify units (e.g., mg/kg vs ppm) and source citation."

if __name__ == "__main__":
    print(answer_question("What is the safe limit for Substance X in Food Y?"))
    print("-" * 50)
    print(answer_question("What is the limit for random chemical Z?"))
