import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from retrieval.contract import RetrievalResult, search_mock_structured

VALID_UNITS = ("mg/kg", "ppm", "mg/l")
FOOD_WORDS = ("food", "milk", "bread", "water", "meat", "cheese", "oil", "juice", "snack", "product")
SUBSTANCE_WORDS = ("substance", "additive", "preservative", "chemical", "residue", "contaminant", "limit")
MIN_SCORE = 0.5

def has_clear_unit(text: str) -> bool:
    t = text.lower()
    return any(unit in t for unit in VALID_UNITS)

def has_number(text: str) -> bool:
    return bool(re.search(r"\d+(\.\d+)?", text))

def has_food_and_substance(query: str) -> bool:
    q = query.lower()
    has_food = any(word in q for word in FOOD_WORDS)
    has_sub = any(word in q for word in SUBSTANCE_WORDS)
    return has_food and has_sub

def format_citation(item: RetrievalResult) -> str:
    page_info = f", p. {item.page}" if item.page is not None else ""
    return f"{item.source}{page_info} [{item.chunk_id}]"

def answer_question(query: str) -> str:
    if not has_food_and_substance(query):
        return f"Question: {query}\nAbstained: Please specify both the food item and the substance/limit being asked about."
    results = search_mock_structured(query)
    if not results:
        return f"Question: {query}\nAbstained: No verified evidence found."
    top = results[0]
    if top.score < MIN_SCORE:
        return f"Question: {query}\nAbstained: Retrieved evidence confidence is too low."
    if not has_number(top.text):
        return f"Question: {query}\nAbstained: Evidence does not show a clear numeric limit."
    if not has_clear_unit(top.text):
        return f"Question: {query}\nAbstained: Evidence is missing a clear unit (such as mg/kg, ppm, or mg/L)."
    citation = format_citation(top)
    return f"Question: {query}\nAnswer: {top.text} (Source: {citation})"

if __name__ == "__main__":
    print(answer_question("What is the safe limit for Substance X in Food Y?"))
    print("-" * 50)
    print(answer_question("What is the limit for unknown chemical Z in milk?"))
