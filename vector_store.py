from config import CHROMA_PATH


class JsonVectorStore:
    def __init__(self, chunks):
        self.chunks = chunks

    @staticmethod
    def cosine(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = sum(x * x for x in a) ** 0.5
        norm_b = sum(y * y for y in b) ** 0.5
        return dot / (norm_a * norm_b) if norm_a and norm_b else 0

    def retrieve(self, query_embedding, week=None, top_k=3):
        chunks = [chunk for chunk in self.chunks if week is None or chunk["week"] == week]
        ranked = sorted(
            (
                {**chunk, "score": self.cosine(query_embedding, chunk["embedding"])}
                for chunk in chunks
            ),
            key=lambda chunk: chunk["score"],
            reverse=True,
        )
        return ranked[:top_k]


class ChromaVectorStore:
    COLLECTION_NAME = "course_chunks"

    def __init__(self, path=CHROMA_PATH):
        try:
            import chromadb
        except ImportError as exc:
            raise RuntimeError("Chroma backend requires chromadb. Install it with: pip install chromadb") from exc
        self.client = chromadb.PersistentClient(path=str(path))
        self.collection = self.client.get_or_create_collection(self.COLLECTION_NAME)

    def build(self, chunks):
        ids = [chunk["id"] for chunk in chunks]
        if ids:
            existing = self.collection.get(ids=ids)
            if existing["ids"]:
                self.collection.delete(ids=existing["ids"])
        self.collection.add(
            ids=ids,
            embeddings=[chunk["embedding"] for chunk in chunks],
            documents=[chunk["content"] for chunk in chunks],
            metadatas=[
                {
                    "week": chunk["week"],
                    "day": chunk["day"],
                    "title": chunk["title"],
                    "source": chunk.get("source", ""),
                    "chunk": chunk.get("chunk", 1),
                }
                for chunk in chunks
            ],
        )

    def retrieve(self, query_embedding, week=None, top_k=3):
        where = {"week": week} if week is not None else None
        result = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where,
            include=["documents", "metadatas", "distances"],
        )
        chunks = []
        for item_id, document, metadata, distance in zip(
            result["ids"][0],
            result["documents"][0],
            result["metadatas"][0],
            result["distances"][0],
        ):
            chunks.append(
                {
                    "id": item_id,
                    "week": metadata.get("week", 0),
                    "day": metadata.get("day", 0),
                    "title": metadata.get("title", ""),
                    "source": metadata.get("source", ""),
                    "chunk": metadata.get("chunk", 1),
                    "content": document,
                    "score": 1 / (1 + distance),
                }
            )
        return chunks

