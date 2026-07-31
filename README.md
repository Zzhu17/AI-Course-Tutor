# AI Course Tutor

A local multi-agent RAG tutor for reviewing Weeks 2-8 of the LLM Engineering course, with Week 7 open-source LoRA fine-tuning materials.

The app uses Ollama through an OpenAI-compatible client, so it runs without an OpenAI API key.

## Features

- Local chat with Ollama models
- Model selection for `llama3.2`, `qwen2.5:7b`, and `phi3`
- Local embeddings with `nomic-embed-text`
- JSON-based vector index for course chunks
- Gradio web interface
- Streaming responses
- Learning modes for answers, quizzes, and progress review
- System prompt for a concise course tutor persona
- Retrieved course context shown in the UI
- Basic evaluation logging for response time, answer length, retrieved chunks, and top similarity
- Evaluation results shown in the UI
- Study memory saved to `study_memory.json`
- Fine-tuning tone guide, 50 ideal Q&A examples, a QLoRA training script, adapter test script, and manual rubric

## Project Structure

```text
app.py                         # Gradio UI wiring
agents/                        # Multi-agent framework
agents/retriever_agent.py      # Retrieves course context through rag.py
agents/tutor_agent.py          # Streams grounded tutor answers
agents/quiz_agent.py           # Creates one short quiz from retrieved context
agents/evaluator_agent.py      # Logs deterministic metrics
agents/memory_agent.py         # Stores study history and review suggestions
agents/framework.py            # Orchestrates retrieve, answer, quiz, eval, and memory
course_notes.py                # Week 2-8 structured course documents
ingest.py                      # Builds rag_index.json from course documents
rag.py                         # Embedding, retrieval, and context formatting
fine_tuning/tutor_tone.md      # Target tutor behavior for future LoRA fine-tuning
fine_tuning/tutor_sft_examples.jsonl  # 50 ideal Q&A examples in chat format
fine_tuning/evaluation_rubric.md      # Manual rubric for tone and teaching quality
fine_tuning/train_qlora.py            # Week 7 style open-source QLoRA training
fine_tuning/generate_with_adapter.py  # Test a trained LoRA adapter
requirements-finetune.txt             # Fine-tuning dependencies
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
What did we learn in Week 6?
What did we learn in Week 7?
What did we learn in Week 8?
How does Gradio help build AI apps?
What is model selection?
How do tokenizers work?
What is chunking?
How should we evaluate RAG?
What is the difference between RAG and fine-tuning?
How does a multi-agent system work?
```

## Learning Modes

The app uses a small multi-agent framework:

- `Answer`: retrieves course context and streams a grounded tutor response.
- `Quiz Me`: retrieves course context and creates one short quiz with a reference answer.
- `Review Progress`: reads `study_memory.json` and suggests what to review next.

This is a deterministic Week 8 style agent system. It does not let an LLM freely choose tools yet; the framework routes by mode so the behavior stays easy to understand.

## Evaluation

The app does not use LLM-as-judge. Evaluation is intentionally simple:

- Automatic metrics are written to `eval_log.csv`.
- Recent automatic metrics are shown in the Gradio UI.
- Low-confidence retrieval is flagged with a deterministic similarity threshold.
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

## Week 7 Fine-Tuning

Week 7 adds an open-source LoRA/QLoRA workflow. The goal is to tune tutor behavior, not memorize course content.

The recommended design is:

1. Keep RAG responsible for course knowledge.
2. Use fine-tuning for stable tutor behavior, tone, correction style, and answer structure.
3. Evaluate the base model and adapter model with the same manual rubric.

Install fine-tuning dependencies in a GPU environment such as Colab:

```bash
pip install -r requirements-finetune.txt
```

Train a small Qwen LoRA adapter:

```bash
python fine_tuning/train_qlora.py
```

Test the adapter:

```bash
python fine_tuning/generate_with_adapter.py "What is the difference between RAG and fine-tuning?"
```

The default base model is `Qwen/Qwen2.5-1.5B-Instruct`. The adapter output is ignored by git because model artifacts can be large.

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
- open-source LoRA/QLoRA training
- learning-focused multi-agent orchestration
