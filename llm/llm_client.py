import os
from typing import List
from llm.gemini_llm import gemini_summarize
from llm.fallback_llm import fallback_summarize


def summarize_with_llm(texts: List[str], max_points: int) -> List[str]:

    provider = os.getenv("LLM_PROVIDER", "gemini").lower()

    if provider == "gemini":
        try:
            print("[GEMINI] Generating summary...")
            return gemini_summarize(texts, max_points)

        except Exception as e:
            print(f"[GEMINI ERROR] {e}")
            print("[FALLBACK LLM] Using rule-based summarization...")

    return fallback_summarize(texts, max_points)
