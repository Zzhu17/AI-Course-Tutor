import csv
import time
from pathlib import Path

from openai import OpenAI
import gradio as gr
from rag import context_for, retrieve, rows_for

MODELS = ["llama3.2", "qwen2.5:7b", "phi3"]
DEFAULT_MODEL = "llama3.2"
EVAL_LOG = Path("eval_log.csv")
EVAL_HEADERS = [
    "timestamp",
    "model",
    "response_time_sec",
    "answer_chars",
    "retrieved_chunk_ids",
    "retrieved_titles",
    "top_similarity_score",
    "question",
]
RETRIEVED_HEADERS = ["score", "week", "day", "title", "content_preview"]

ollama = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)

SYSTEM_PROMPT = """
You are an AI Course Tutor for the LLM Engineering course.
Explain concepts clearly and guide the student step by step.
Keep answers concise unless the student asks for more detail.
Answer using the retrieved course context.
If the context is not enough, say what is missing.
Do not invent course details.
""".strip()


def log_eval(model, message, reply, elapsed, chunks):
    new_file = not EVAL_LOG.exists()
    with EVAL_LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(EVAL_HEADERS)
        writer.writerow([
            time.strftime("%Y-%m-%d %H:%M:%S"),
            model,
            f"{elapsed:.2f}",
            len(reply),
            "|".join(chunk["id"] for chunk in chunks),
            "|".join(chunk["title"] for chunk in chunks),
            f"{chunks[0]['score']:.3f}" if chunks else "",
            message,
        ])


def read_eval_rows(limit=20):
    if not EVAL_LOG.exists():
        return []
    with EVAL_LOG.open(newline="", encoding="utf-8") as f:
        rows = [row for row in csv.DictReader(f) if all(header in row for header in EVAL_HEADERS)]
    return [[row[h] for h in EVAL_HEADERS] for row in rows[-limit:]]


def eval_summary():
    if not EVAL_LOG.exists():
        return []
    with EVAL_LOG.open(newline="", encoding="utf-8") as f:
        rows = [row for row in csv.DictReader(f) if all(header in row for header in EVAL_HEADERS)]

    by_model = {}
    for row in rows:
        item = by_model.setdefault(row["model"], {"count": 0, "time": 0.0, "chars": 0, "score": 0.0})
        item["count"] += 1
        item["time"] += float(row["response_time_sec"])
        item["chars"] += int(row["answer_chars"])
        item["score"] += float(row["top_similarity_score"] or 0)

    return [
        [model, data["count"], f"{data['time'] / data['count']:.2f}", round(data["chars"] / data["count"]), f"{data['score'] / data['count']:.3f}"]
        for model, data in by_model.items()
    ]


def refresh_eval_tables():
    return eval_summary(), read_eval_rows()


def answer(message, history, selected_model):
    started = time.perf_counter()
    chunks = retrieve(message)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.append({"role": "system", "content": f"Retrieved course context:\n{context_for(chunks)}"})
    messages += history
    messages.append({"role": "user", "content": message})

    stream = ollama.chat.completions.create(
        model=selected_model,
        messages=messages,
        max_tokens=350,
        stream=True
    )

    reply = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        reply += delta
        yield reply, rows_for(chunks)

    log_eval(selected_model, message, reply, time.perf_counter() - started, chunks)


def add_user_message(message, history):
    return "", history + [{"role": "user", "content": message}]


def stream_answer(history, selected_model):
    message = history[-1]["content"]
    prior = history[:-1]
    for reply, context_rows in answer(message, prior, selected_model):
        yield prior + [{"role": "user", "content": message}, {"role": "assistant", "content": reply}], context_rows


model_selector = gr.Dropdown(MODELS, value=DEFAULT_MODEL, label="Model")

with gr.Blocks() as demo:
    chatbot = gr.Chatbot()
    message = gr.Textbox(label="Ask about LLM Engineering")
    model_selector.render()
    retrieved = gr.Dataframe(headers=RETRIEVED_HEADERS, interactive=False, label="Retrieved Context")
    message.submit(add_user_message, [message, chatbot], [message, chatbot]).then(
        stream_answer, [chatbot, model_selector], [chatbot, retrieved]
    )
    gr.Markdown("## Evaluation Results")
    refresh = gr.Button("Refresh evaluation results")
    summary = gr.Dataframe(
        headers=["model", "runs", "avg_response_time_sec", "avg_answer_chars", "avg_top_similarity_score"],
        value=eval_summary,
        interactive=False
    )
    recent = gr.Dataframe(headers=EVAL_HEADERS, value=read_eval_rows, interactive=False)
    refresh.click(refresh_eval_tables, outputs=[summary, recent])

if __name__ == "__main__":
    demo.launch()
