# AI Course Tutor

A local Gradio chatbot for reviewing Weeks 2-4 of the LLM Engineering course.

The app uses Ollama through an OpenAI-compatible client, so it runs without an OpenAI API key.

## Features

- Local chat with Ollama models
- Model selection for `llama3.2`, `qwen2.5:7b`, and `phi3`
- Gradio web interface
- Streaming responses
- System prompt for a concise course tutor persona
- Week 2-4 course notes injected as context for relevant questions
- Basic evaluation logging for response time, answer length, model, and context use
- Evaluation results shown in the UI

## Project Structure

```text
app.py            # Gradio app and Ollama chat logic
course_notes.py   # Week 2-4 course summaries and lookup helper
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
```

## Setup

```bash
python3.10 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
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
How does Gradio help build AI apps?
Explain tool calling in simple terms.
Why is streaming useful in a chatbot?
What is model selection?
How do tokenizers work?
```

## Evaluation

The app does not use LLM-as-judge. Evaluation is intentionally simple:

- Automatic metrics are written to `eval_log.csv`.
- Recent automatic metrics are shown in the Gradio UI.
- Human scores are entered in `manual_eval_template.csv`.

Manual scores use a 1-5 scale:

```text
Correctness   Is the answer accurate?
Groundedness  Is it based on the course notes?
Clarity       Is it easy to understand?
Conciseness   Is it brief enough?
Speed         Does it feel responsive?
```

## Course Focus

This project practices the main Week 2 concepts:

- model API calls
- chat message history
- system prompts
- Gradio interfaces
- streaming output
- lightweight context injection
- local model selection
