from agent.pipeline import run_pipeline

def run_tests() -> None:
    ok = run_pipeline("What is the safe limit for Substance X in Food Y?")
    assert ok["grade"] == "answer" and "5 mg/kg" in ok["answer"], f"Failed valid query: {ok}"
    assert len(ok["citations"]) == 1 and ok["citations"][0]["chunk_id"] == "sample-doc-p12-c1", f"Missing citation: {ok}"

    ambiguous = run_pipeline("What is the limit?")
    assert ambiguous["route"] == "clarify_or_abstain" and ambiguous["grade"] == "abstain", f"Failed ambiguous query: {ambiguous}"

    missing = run_pipeline("What is the limit for unknown chemical Z in milk?")
    assert missing["grade"] == "abstain" and missing["citations"] == [], f"Failed missing evidence query: {missing}"

    print("All pipeline tests passed!")

if __name__ == "__main__":
    run_tests()
