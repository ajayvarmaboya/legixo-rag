from app.config import RELEVANCE_THRESHOLD


def filter_relevant_chunks(
    results: list[dict],
) -> list[dict]:

    relevant = [
        result
        for result in results
        if result["combined_score"] >= RELEVANCE_THRESHOLD
    ]

    return relevant