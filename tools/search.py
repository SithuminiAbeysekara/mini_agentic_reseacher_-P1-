import os
from typing import List
from ddgs import DDGS
import wikipedia
from data.fallback_corpus import FALLBACK_CORPUS

MAX_RESULTS = int(os.getenv("MAX_SEARCH_RESULTS", 5))


def search(query: str, max_results: int = MAX_RESULTS) -> List[str]:

    results = []

    # Option 1: DuckDuckGo
    results = _search_duckduckgo(query, max_results)
    if results:
        return results

    # Option 2: Wikipedia
    results = _search_wikipedia(query)
    if results:
        return results

    # Option 3: Fallback corpus
    results = _search_fallback(query)
    return results


def _search_duckduckgo(query: str, max_results: int) -> List[str]:
    try:
        results = []
        english_query = query + " lang:en"

        with DDGS() as ddgs:
            search_results = ddgs.text(
                english_query,
                max_results=max_results * 2,
                region='us-en'
            )

            for r in search_results:
                if "body" in r and r["body"]:
                    text = r["body"]
                    if _is_english(text) and len(text) > 50:
                        results.append(text)
                        if len(results) >= max_results:
                            break

        return results if results else []

    except Exception:
        return []


def _is_english(text: str) -> bool:
    non_latin = sum(1 for c in text if ord(c) > 127)
    if non_latin / len(text) > 0.3:
        return False

    common_words = ['the', 'is', 'are', 'and', 'or', 'in',
                    'to', 'of', 'for', 'with', 'on', 'at', 'ai', 'agent']
    text_lower = text.lower()
    word_count = sum(1 for word in common_words if f' {word} ' in text_lower)

    return word_count >= 2


def _search_wikipedia(query: str) -> List[str]:
    try:
        wikipedia.set_lang("en")
        search_results = wikipedia.search(query, results=3)

        if not search_results:
            return []

        summaries = []
        for title in search_results[:2]:
            try:
                summary = wikipedia.summary(
                    title, sentences=4, auto_suggest=False)
                if summary and len(summary) > 100:
                    summaries.append(summary)
            except:
                continue

        return summaries if summaries else []

    except Exception:
        return []


def _search_fallback(query: str) -> List[str]:
    """Use local fallback corpus."""
    query_lower = query.lower()

    if query_lower in FALLBACK_CORPUS:
        return FALLBACK_CORPUS[query_lower]

    for key in FALLBACK_CORPUS:
        if any(word in key for word in query_lower.split() if len(word) > 3):
            return FALLBACK_CORPUS[key]

    return FALLBACK_CORPUS.get("agentic ai", [
        "Agentic AI systems operate autonomously to achieve goals through planning and tool use."
    ])
