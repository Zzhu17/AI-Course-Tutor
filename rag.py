import json
import math
import re

from openai import OpenAI

from config import EMBED_MODEL, OLLAMA_URL, RAG_INDEX_PATH, TOP_K, VECTOR_BACKEND
from course_notes import COURSE_DOCUMENTS
from vector_store import ChromaVectorStore, JsonVectorStore

INDEX_PATH = RAG_INDEX_PATH

ollama = OpenAI(api_key="ollama", base_url=OLLAMA_URL)


def embed(text):
    response = ollama.embeddings.create(model=EMBED_MODEL, input=text)
    return response.data[0].embedding


def build_index(documents=None):
    documents = documents or COURSE_DOCUMENTS
    chunks = []
    for doc in documents:
        chunks.append({**doc, "embedding": embed(f"{doc['title']}\n{doc['content']}")})
    INDEX_PATH.write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    if VECTOR_BACKEND == "chroma":
        ChromaVectorStore().build(chunks)
    return chunks


def load_index():
    if not INDEX_PATH.exists():
        raise FileNotFoundError(f"{INDEX_PATH} not found. Run: python ingest.py")
    return json.loads(INDEX_PATH.read_text(encoding="utf-8"))


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0


def retrieve(question, top_k=TOP_K):
    query_embedding = embed(question)
    week_match = re.search(r"\bweek\s*([2-8])\b|\bweek([2-8])\b", question.lower())
    week = int(next(group for group in week_match.groups() if group)) if week_match else None
    if VECTOR_BACKEND == "chroma":
        return ChromaVectorStore().retrieve(query_embedding, week=week, top_k=top_k)
    return JsonVectorStore(load_index()).retrieve(query_embedding, week=week, top_k=top_k)


def context_for(chunks):
    return "\n\n".join(
        f"[{chunk['id']}] Week {chunk['week']} Day {chunk['day']}: {chunk['title']}\n{chunk['content']}"
        for chunk in chunks
    )


def rows_for(chunks):
    return [
        [
            f"{chunk['score']:.3f}",
            chunk["week"],
            chunk["day"],
            chunk["title"],
            chunk["content"][:240],
        ]
        for chunk in chunks
    ]
