from dataclasses import dataclass

@dataclass
class RetrievalResult:
    chunk_id: str
    text: str
    score: float
    source: str
    page: int | None = None

def search_mock_structured(query: str) -> list[RetrievalResult]:
    q = query.lower()
    if "substance x" in q and "food y" in q:
        return [
            RetrievalResult(
                chunk_id="sample-doc-p12-c1",
                text="Maximum limit for Substance X in Food Y is 5 mg/kg.",
                score=0.95,
                source="Sample Doc",
                page=12,
            )
        ]
    return []

if __name__ == "__main__":
    print(search_mock_structured("What is the safe limit for Substance X in Food Y?"))
