# Deployment and Sharing

This MVP is designed to run locally with Ollama. Deployment is possible, but each option has tradeoffs.

## Local Demo

```bash
python app.py
```

Set this in `.env` to create a temporary public Gradio link:

```text
GRADIO_SHARE=true
```

## Docker

The Docker image runs the Gradio app, but it still needs access to an Ollama server.

```bash
docker build -t ai-course-tutor .
docker run --env OLLAMA_URL=http://host.docker.internal:11434/v1 -p 7860:7860 ai-course-tutor
```

## Hugging Face Spaces

This requires a Hugging Face account. If the Space needs private models or private datasets, it also needs a Hugging Face token.

Suggested Space setup:

- SDK: Gradio
- Python: 3.10+
- Add `requirements.txt`
- Set `OLLAMA_URL` to a reachable model service, or replace Ollama with a hosted model

## Registration Notes

- Local app: no registration.
- Gradio temporary share link: no account, but it depends on Gradio's sharing service.
- Hugging Face Spaces: requires Hugging Face registration.
- Pushing LoRA adapters to Hugging Face Hub: requires Hugging Face registration and write token.
- W&B training tracking: requires Weights & Biases registration.

