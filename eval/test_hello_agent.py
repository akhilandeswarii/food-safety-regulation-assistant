import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from agent.hello_agent import answer_question, has_clear_unit, has_number

def run_tests() -> None:
    ok_result = answer_question("What is the safe limit for Substance X in Food Y?")
    assert "Answer:" in ok_result and "5 mg/kg" in ok_result, f"Unexpected result: {ok_result}"

    missing_context = answer_question("What is the limit?")
    assert "Abstained:" in missing_context, f"Expected abstention for missing context: {missing_context}"

    missing_evidence = answer_question("What is the limit for chemical Z in milk?")
    assert "Abstained:" in missing_evidence, f"Expected abstention for missing evidence: {missing_evidence}"

    assert has_number("Limit is 5 mg/kg") is True
    assert has_number("Limit is unknown") is False
    assert has_clear_unit("Limit is 5 mg/kg") is True
    assert has_clear_unit("Limit is 5") is False

    print("All starter agent safety tests passed!")

if __name__ == "__main__":
    run_tests()
