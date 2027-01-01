import re
from pathlib import Path
from ops.trace_logger import run_with_trace

def load_questions(path: str = "eval/starter_questions.md") -> list[str]:
    text = Path(path).read_text(encoding="utf-8")
    return re.findall(r"^\d+\.\s+(.+)$", text, flags=re.MULTILINE)

def main() -> None:
    questions = load_questions()
    answered = 0
    abstained = 0
    for q in questions:
        res = run_with_trace(q)
        if res["grade"] == "answer":
            answered += 1
        else:
            abstained += 1
    print(f"Total evaluated: {len(questions)}")
    print(f"Answered: {answered}")
    print(f"Abstained: {abstained}")

if __name__ == "__main__":
    main()
