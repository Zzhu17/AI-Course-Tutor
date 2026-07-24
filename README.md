# AI Course Tutor

A local RAG chatbot for reviewing Weeks 2-5 of the LLM Engineering course.

The app uses Ollama through an OpenAI-compatible client, so it runs without an OpenAI API key.

## Features

- Local chat with Ollama models
- Model selection for `llama3.2`, `qwen2.5:7b`, and `phi3`
- Local embeddings with `nomic-embed-text`
- JSON-based vector index for course chunks
- Gradio web interface
- Streaming responses
- System prompt for a concise course tutor persona
- Retrieved course context shown in the UI
- Basic evaluation logging for response time, answer length, retrieved chunks, and top similarity
- Evaluation results shown in the UI

## Project Structure

```text
app.py            # Gradio app and Ollama chat logic
course_notes.py   # Week 2-5 structured course documents
ingest.py         # Builds rag_index.json from course documents
rag.py            # Embedding, retrieval, and context formatting
manual_eval_template.csv  # Manual scoring sheet for model comparison
requirements.txt  # Python dependencies
```

## Requirements

- Python 3.10+
- Ollama installed and running
- At least one supported Ollama model pulled locally

Check your local models:

```bash
ollama list
```

Pull the model if needed:

```bash
ollama pull llama3.2
ollama pull qwen2.5:7b
ollama pull phi3
ollama pull nomic-embed-text
```

## Setup

```bash
python3.10 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python ingest.py
```

## Run

```bash
python app.py
```

Open the local Gradio URL printed in the terminal, usually:

```text
http://127.0.0.1:7860
```

## Example Questions

```text
What did we learn in Week 2?
What did we learn in Week 3?
What did we learn in Week 4?
What did we learn in Week 5?
How does Gradio help build AI apps?
What is model selection?
How do tokenizers work?
What is chunking?
How should we evaluate RAG?
```

## Evaluation

The app does not use LLM-as-judge. Evaluation is intentionally simple:

- Automatic metrics are written to `eval_log.csv`.
- Recent automatic metrics are shown in the Gradio UI.
- Human scores are entered in `manual_eval_template.csv`.

Manual scores use a 1-5 scale:

```text
Retrieval correctness  Are the retrieved chunks relevant?
Answer groundedness    Is the answer based on retrieved context?
Correctness            Is the answer accurate?
Clarity                Is it easy to understand?
Conciseness            Is it brief enough?
Speed                  Does it feel responsive?
```

## Course Focus

This project practices these LLM Engineering concepts:

- model API calls and streaming
- Gradio interfaces
- local model selection
- embeddings
- vector retrieval
- RAG context injection
- retrieval and answer evaluation
