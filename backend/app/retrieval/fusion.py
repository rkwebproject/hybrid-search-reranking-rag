def reciprocal_rank_fusion(result_lists, k=60):
    scores = {}
    for result in result_lists:
        for rank, doc_id in enumerate(
            result,
            start=1
        ):
            scores[doc_id] = (
                scores.get(doc_id, 0) + 1 / (k + rank)
            )

    return sorted(
        scores.items(),
        key = lambda item: item[1],
        reverse=True
    )