def search_mock(query: str) -> str:
    return "Sample rule: Permissible limit for Substance X in Food Y is 5 mg/kg (Source: Sample Doc, p. 12)."

def answer_question(query: str) -> str:
    evidence = search_mock(query)
    return f"Question: {query}\nAnswer based on evidence: {evidence}"

if __name__ == "__main__":
    print(answer_question("What is the safe limit for Substance X in Food Y?"))
