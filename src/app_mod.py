def evaluate_needle_recall(responses_by_depth: dict[str, str], expected_needle: str) -> dict:
    hits = {d: (expected_needle.lower() in r.lower()) for d, r in responses_by_depth.items()}
    rate = round(sum(hits.values()) / max(1, len(hits)), 4)
    return {'depth_hits': hits, 'recall': rate}
