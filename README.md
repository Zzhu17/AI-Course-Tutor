# AI Course Tutor

A local RAG chatbot for reviewing Weeks 2-5 of the LLM Engineering course, with Week 6 fine-tuning preparation materials.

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
- Fine-tuning tone guide, 50 ideal Q&A examples, and a manual rubric for future LoRA training

## Project Structure

```text
app.py                         # Gradio app and Ollama chat logic
course_notes.py                # Week 2-5 structured course documents
ingest.py                      # Builds rag_index.json from course documents
rag.py                         # Embedding, retrieval, and context formatting
fine_tuning/tutor_tone.md      # Target tutor behavior for future LoRA fine-tuning
fine_tuning/tutor_sft_examples.jsonl  # 50 ideal Q&A examples in chat format
fine_tuning/evaluation_rubric.md      # Manual rubric for tone and teaching quality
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

The fine-tuning rubric in `fine_tuning/evaluation_rubric.md` focuses on behavior quality:

- tone consistency
- pedagogical structure
- correction quality
- groundedness
- conciseness

## Fine-Tuning Preparation

Week 6 prepares the project for fine-tuning, but it does not fine-tune a model yet.

The current plan is:

1. Keep RAG responsible for course knowledge.
2. Use fine-tuning later for stable tutor behavior, tone, and answer structure.
3. Use `fine_tuning/tutor_sft_examples.jsonl` as the starting dataset for Week 7 open-source LoRA fine-tuning.

## Course Focus

This project practices these LLM Engineering concepts:

- model API calls and streaming
- Gradio interfaces
- local model selection
- embeddings
- vector retrieval
- RAG context injection
- retrieval and answer evaluation
- fine-tuning data design
- tutor behavior evaluation
