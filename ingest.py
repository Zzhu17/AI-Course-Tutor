import argparse

from config import COURSE_MATERIALS_DIR
from course_notes import COURSE_DOCUMENTS
from document_ingest import load_course_documents
from rag import INDEX_PATH, build_index


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the RAG index from structured notes or course files.")
    parser.add_argument("--source-dir", default=None, help="Directory containing .md, .txt, or .pdf course files.")
    args = parser.parse_args()

    documents = load_course_documents(args.source_dir or COURSE_MATERIALS_DIR) if args.source_dir else COURSE_DOCUMENTS
    chunks = build_index(documents)
    print(f"Wrote {len(chunks)} chunks to {INDEX_PATH}")
