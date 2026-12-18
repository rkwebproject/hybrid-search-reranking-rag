from sentence_transformers import CrossEncoder

class DocumentReranker:


    def __int__(self):

        self.modal = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2",
            device="cpu"
        )

    def rerank(self, query, documents):

        pairs = [
            (query, doc["text"])
            for doc in documents
        ]


        scores = self.modal.predict(pairs)

        ranked = []

        for doc, score in zip(documents, scores):
            ranked.append({
                **doc,
                "rerank_score": float(score)
            })


        return sorted(
            ranked,
            key=lambda x: x["rerank_score"],
            reverse=True
        )

