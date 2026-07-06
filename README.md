# AI Course Tutor

A local Gradio chatbot for reviewing Week 2 of the LLM Engineering course.

The app uses Ollama through an OpenAI-compatible client, so it runs without an OpenAI API key.

## Features

- Local chat with `llama3.2` via Ollama
- Gradio web interface
- Streaming responses
- System prompt for a concise course tutor persona
- Week 2 course notes injected as context for relevant questions

## Project Structure

```text
app.py            # Gradio app and Ollama chat logic
course_notes.py   # Week 2 course summary and lookup helper
requirements.txt  # Python dependencies
```

## Requirements

- Python 3.10+
- Ollama installed and running
- `llama3.2` pulled locally

Check your local models:

```bash
ollama list
```

Pull the model if needed:

```bash
ollama pull llama3.2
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
How does Gradio help build AI apps?
Explain tool calling in simple terms.
Why is streaming useful in a chatbot?
```

## Course Focus

This project practices the main Week 2 concepts:

- model API calls
- chat message history
- system prompts
- Gradio interfaces
- streaming output
- lightweight context injection
