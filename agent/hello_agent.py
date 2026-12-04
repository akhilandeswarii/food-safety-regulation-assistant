import re

VALID_UNITS = ("mg/kg", "ppm", "mg/l")

def has_clear_unit(text: str) -> bool:
    t = text.lower()
    return any(unit in t for unit in VALID_UNITS)

def has_number(text: str) -> bool:
    return bool(re.search(r"\d+(\.\d+)?", text))

def search_mock(query: str) -> str | None:
    q = query.lower()
    if "substance x" in q and "food y" in q:
        return "Maximum limit for Substance X in Food Y is 5 mg/kg (Source: Sample Doc, p. 12)."
    return None

def answer_question(query: str) -> str:
    evidence = search_mock(query)
    if not evidence:
        return f"Question: {query}\nAbstained: No verified evidence found."
    if not has_number(evidence):
        return f"Question: {query}\nAbstained: Evidence does not show a clear numeric limit."
    if not has_clear_unit(evidence):
        return f"Question: {query}\nAbstained: Evidence is missing a clear unit (such as mg/kg, ppm, or mg/L)."
    return f"Question: {query}\nAnswer: {evidence}"

if __name__ == "__main__":
    print(answer_question("What is the safe limit for Substance X in Food Y?"))
    print("-" * 50)
    print(answer_question("What is the limit for unknown chemical Z?"))
