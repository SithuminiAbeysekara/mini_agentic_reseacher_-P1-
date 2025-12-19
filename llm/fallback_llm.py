from typing import List
import re


def fallback_summarize(texts: List[str], max_points: int) -> List[str]:

    print("[FALLBACK LLM] Using rule-based summarization...")

    if not texts:
        return []

    clean_texts = [t for t in texts if _is_valid_text(t)]

    if not clean_texts:
        print(
            "[FALLBACK LLM] Warning: No valid English content found, using original texts")
        clean_texts = texts

    summary_points = []

    for text in clean_texts:
        if len(summary_points) >= max_points:
            break

        sentences = _split_sentences(text)

        for sentence in sentences:
            if len(summary_points) >= max_points:
                break

            if _is_good_sentence(sentence):
                summary_points.append(sentence.strip())

    if len(summary_points) < max_points:
        for text in clean_texts:
            if len(summary_points) >= max_points:
                break
            if text not in summary_points and _is_valid_text(text):
                chunk = text[:300] + "..." if len(text) > 300 else text
                summary_points.append(chunk)

    result = summary_points[:max_points]
    print(f"[FALLBACK LLM]  Extracted {len(result)} points")
    return result


def _is_valid_text(text: str) -> bool:
    if not text or len(text) < 20:
        return False

    non_ascii = sum(1 for c in text if ord(c) > 127)
    if non_ascii / len(text) > 0.3:
        return False

    common_words = ['the', 'is', 'are', 'and', 'or',
                    'in', 'to', 'of', 'for', 'with', 'ai', 'agent']
    text_lower = text.lower()
    word_count = sum(1 for word in common_words if word in text_lower)

    return word_count >= 2


def _split_sentences(text: str) -> List[str]:
    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]


def _is_good_sentence(sentence: str) -> bool:

    if len(sentence) < 40:
        return False

    if len(sentence) > 400:
        return False

    words = re.findall(r'\b[a-zA-Z]{3,}\b', sentence)
    if len(words) < 5:
        return False

    if not _is_valid_text(sentence):
        return False

    skip_phrases = [
        "click here", "read more", "subscribe", "cookie", "terms of service",
        "wörterbuch", "übersetzung", "lernen sie", "forum", "vokabeltrainer",
        "对应中文", "企业版", "版本", "安装"  # Chinese terms
    ]

    sentence_lower = sentence.lower()
    if any(phrase in sentence_lower for phrase in skip_phrases):
        return False
    relevant_keywords = [
        'ai', 'agent', 'agentic', 'system', 'model', 'enterprise',
        'automation', 'technology', 'intelligence', 'workflow', 'data'
    ]

    has_relevant_content = any(
        keyword in sentence_lower for keyword in relevant_keywords)

    return has_relevant_content
