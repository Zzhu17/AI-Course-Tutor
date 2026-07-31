from rag import context_for, retrieve, rows_for


class RetrieverAgent:
    def run(self, question):
        chunks = retrieve(question)
        return {
            "chunks": chunks,
            "context": context_for(chunks),
            "rows": rows_for(chunks),
        }

