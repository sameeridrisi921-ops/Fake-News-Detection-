"""Text Statistics Helpers

Used to generate small explainability metrics for the report:
- word count
- sentence count
- uppercase ratio (often high in clickbait)
- url count
- exclamation count
- question count

These features are NOT used in the ML model by default, but can be used to
extend the project (hybrid scoring).
"""

import re

def word_count(text: str) -> int:
    return len(re.findall(r"\w+", text or ""))

def sentence_count(text: str) -> int:
    return max(1, len(re.findall(r"[\.!?]+", text or "")))

def uppercase_ratio(text: str) -> float:
    t = text or ""
    if not t:
        return 0.0
    up = sum(1 for c in t if c.isupper())
    return round((up / max(1, len(t))) * 100.0, 2)

def url_count(text: str) -> int:
    return len(re.findall(r"http\S+|www\.\S+", text or ""))

def exclamation_count(text: str) -> int:
    return (text or "").count("!")

def question_count(text: str) -> int:
    return (text or "").count("?")
