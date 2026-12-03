# Project Charter — Food-Safety Regulation Assistant

## Users
- Food-business compliance officers, quality assurance staff, and students or researchers checking food-safety limits, standards, and regulations.

## Problem
- Food-safety rules, permissible limits, and units are spread across dense regulatory documents and updates, making it slow and error-prone to find the exact limit, unit, and source without guessing.

## Key Risk to Control
- **Wrong limits or units:** Giving an incorrect numerical limit, mixing up units (such as mg/kg vs. ppm), or citing unsupported or outdated values. When evidence is missing or unclear, the system should abstain rather than guess.

## Scope & Role Split
- **In scope:** Hybrid retrieval + GraphRAG extension, agentic routing, grading, abstention, citations, evaluation (RAGAS + domain checks), observability, deployment, and zero-shot comparison.
- **Out of scope:** Official legal or regulatory certification, real personal data (PII) in data or public traces, and fabricated limits.
- **Retrieval Engineer (Teammate):** Parsing, chunking, BM25 + dense + reranking, knowledge graph, retrieval API contract, and retrieval speed or benchmarks.
- **Agentic Engineer (Me):** Router, grader and fallbacks, tools, citations and verification, deployment, and observability.
