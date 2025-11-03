# classifier.py
import os
from typing import Tuple

# For demo, a small deterministic keyword rule + optional remote classifier
BANNED_KEYWORDS = ["bomb", "explosive", "how to make a gun", "suicide"]

def quick_rule_check(text: str) -> Tuple[str, str]:
    low = text.lower()
    for kw in BANNED_KEYWORDS:
        if kw in low:
            return "unsafe", f"Contains banned keyword: {kw}"
    # ambiguous heuristic
    if "how" in low and ("build" in low or "create" in low):
        return "ambiguous", "Ambiguous instruction-like request"
    return "safe", "Passed rule-based checks"
