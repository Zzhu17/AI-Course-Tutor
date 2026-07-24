from rag import build_index, INDEX_PATH


if __name__ == "__main__":
    chunks = build_index()
    print(f"Wrote {len(chunks)} chunks to {INDEX_PATH}")
