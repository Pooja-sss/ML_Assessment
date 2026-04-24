from __future__ import annotations

import json
import math
from collections import Counter
from typing import Iterable


SAMPLE_INPUTS = [
    "Need a landing page for my gym membership campaign",
    "Looking for an automated funnel for webinar leads",
    "Need chatbot replies for real estate inquiries",
    "Want to generate ad creatives for a fitness brand",
    "Need follow-up email automation for coaching leads",
]

QUERY = "I want a funnel to collect webinar signups"

STOPWORDS = {
    "a",
    "an",
    "and",
    "for",
    "i",
    "my",
    "the",
    "to",
    "want",
}


def tokenize(text: str) -> list[str]:
    return [
        token
        for token in (word.strip(".,!?").lower() for word in text.split())
        if token and token not in STOPWORDS
    ]


def vectorize(text: str) -> Counter[str]:
    return Counter(tokenize(text))


def cosine_similarity(vec_a: Counter[str], vec_b: Counter[str]) -> float:
    common = set(vec_a) & set(vec_b)
    dot_product = sum(vec_a[token] * vec_b[token] for token in common)
    norm_a = math.sqrt(sum(value * value for value in vec_a.values()))
    norm_b = math.sqrt(sum(value * value for value in vec_b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)


def find_top_match(query: str, candidates: Iterable[str]) -> dict[str, object]:
    query_vector = vectorize(query)
    scored = []

    for candidate in candidates:
        score = cosine_similarity(query_vector, vectorize(candidate))
        scored.append({"input": candidate, "score": round(score, 4)})

    scored.sort(key=lambda item: item["score"], reverse=True)
    return {
        "query": query,
        "top_match": scored[0],
        "all_scores": scored,
    }


def main() -> int:
    result = find_top_match(QUERY, SAMPLE_INPUTS)
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
