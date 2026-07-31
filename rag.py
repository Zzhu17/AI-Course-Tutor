import json
import math
import re
from pathlib import Path

from openai import OpenAI

from course_notes import COURSE_DOCUMENTS

INDEX_PATH = Path("rag_index.json")
EMBED_MODEL = "nomic-embed-text"
TOP_K = 3

ollama = OpenAI(api_key="ollama", base_url="http://localhost:11434/v1")


def embed(text):
    response = ollama.embeddings.create(model=EMBED_MODEL, input=text)
    return response.data[0].embedding


def build_index():
    chunks = []
    for doc in COURSE_DOCUMENTS:
        chunks.append({**doc, "embedding": embed(f"{doc['title']}\n{doc['content']}")})
    INDEX_PATH.write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    return chunks


def load_index():
    return json.loads(INDEX_PATH.read_text(encoding="utf-8"))


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


def retrieve(question, top_k=TOP_K):
    query_embedding = embed(question)
    week_match = re.search(r"\bweek\s*([2-8])\b|\bweek([2-8])\b", question.lower())
    week = int(next(group for group in week_match.groups() if group)) if week_match else None
    chunks = [chunk for chunk in load_index() if week is None or chunk["week"] == week]
    ranked = sorted(
        (
            {**chunk, "score": cosine(query_embedding, chunk["embedding"])}
            for chunk in chunks
        ),
        key=lambda chunk: chunk["score"],
        reverse=True,
    )
    return ranked[:top_k]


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
