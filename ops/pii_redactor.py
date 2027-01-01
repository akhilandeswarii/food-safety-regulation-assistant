import re

def redact_pii(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", text)
    text = re.sub(r"\b\d{10}\b", "[PHONE]", text)
    return text

if __name__ == "__main__":
    sample = "Contact test@example.com or 9876543210 about Substance X limit in Food Y."
    print(redact_pii(sample))
