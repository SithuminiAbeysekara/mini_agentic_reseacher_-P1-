from typing import List
from llm.llm_client import summarize_with_llm


def summarize(texts: List[str], max_points: int) -> List[str]:

    if not texts:
        return []

    try:
        return summarize_with_llm(texts, max_points)

    except Exception as e:
        print(f"[SUMMARIZE ERROR] {e}")
        print("[SUMMARIZE] Returning raw text as fallback")
        return texts[:max_points]
