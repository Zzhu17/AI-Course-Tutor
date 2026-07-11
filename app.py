import csv
import time
from pathlib import Path

from openai import OpenAI
import gradio as gr
from course_notes import course_context_for

MODELS = ["llama3.2", "qwen2.5:7b", "phi3"]
DEFAULT_MODEL = "llama3.2"
EVAL_LOG = Path("eval_log.csv")

ollama = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)

SYSTEM_PROMPT = """
You are an AI Course Tutor for the LLM Engineering course.
Explain concepts clearly and guide the student step by step.
Keep answers concise unless the student asks for more detail.
""".strip()


def log_eval(model, message, reply, elapsed, context_used):
    new_file = not EVAL_LOG.exists()
    with EVAL_LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "model", "response_time_sec", "answer_chars", "context_used", "question"])
        writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), model, f"{elapsed:.2f}", len(reply), context_used, message])


def chat(message, history, selected_model):
    started = time.perf_counter()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    context = course_context_for(message)
    if context:
        messages.append({"role": "system", "content": f"Relevant course notes:\n{context}"})
    messages += history
    messages.append({"role": "user", "content": message})

    stream = ollama.chat.completions.create(
        model=selected_model,
        messages=messages,
        stream=True
    )

    reply = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        reply += delta
        yield reply

    log_eval(selected_model, message, reply, time.perf_counter() - started, bool(context))


model_selector = gr.Dropdown(MODELS, value=DEFAULT_MODEL, label="Model")
demo = gr.ChatInterface(fn=chat, additional_inputs=[model_selector])

if __name__ == "__main__":
    demo.launch()
