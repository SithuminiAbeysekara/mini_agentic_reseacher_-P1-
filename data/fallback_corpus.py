from typing import List

FALLBACK_CORPUS = {
    "agentic ai trends 2025": [
        "Agentic AI systems are evolving toward autonomous planning, tool usage, and multi-step reasoning.",
        "Multi-agent collaboration is becoming common, enabling agents to work together on complex workflows.",
        "Governance, safety, and human oversight are now essential for production-grade agentic systems."
    ],

    "enterprise agentic ai use cases": [
        "AI agents automate IT operations by detecting incidents and resolving issues autonomously.",
        "Customer support agents handle end-to-end queries by accessing systems and maintaining context."
    ],

    "agentic ai": [
        "Agentic AI refers to autonomous systems that can plan, decide, and act toward goals.",
        "Unlike chatbots, agentic systems maintain memory and execute multi-step workflows."
    ]
}


def get_fallback_content(query: str) -> List[str]:

    query_lower = query.lower()

    if query_lower in FALLBACK_CORPUS:
        return FALLBACK_CORPUS[query_lower]

    matches = []
    query_words = set(word for word in query_lower.split() if len(word) > 3)

    for key, content in FALLBACK_CORPUS.items():
        key_words = set(key.split())
        overlap = len(query_words & key_words)

        if overlap >= 1:
            matches.append((overlap, content))

    if matches:
        matches.sort(reverse=True, key=lambda x: x[0])
        return matches[0][1]

    return FALLBACK_CORPUS.get("agentic ai", [
        "Agentic AI refers to autonomous systems that can plan, reason, and act independently to achieve goals."
    ])
