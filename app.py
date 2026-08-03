import gradio as gr

from agents import AgentFramework
from agents.evaluator_agent import EVAL_HEADERS
from agents.framework import MODES
from agents.memory_agent import MEMORY_HEADERS
from config import CHAT_MODELS, DEFAULT_MODEL, GRADIO_SHARE

RETRIEVED_HEADERS = ["score", "week", "day", "title", "content_preview"]
framework = AgentFramework()


def refresh_eval_tables():
    return framework.eval_summary(), framework.eval_dashboard(), framework.eval_rows()


def add_user_message(message, history):
    return "", history + [{"role": "user", "content": message}]


def stream_answer(history, selected_model, selected_mode):
    message = history[-1]["content"]
    prior = history[:-1]
    for reply, context_rows, memory_rows in framework.stream(message, prior, selected_model, selected_mode):
        yield (
            prior + [{"role": "user", "content": message}, {"role": "assistant", "content": reply}],
            context_rows,
            memory_rows,
        )


def record_quiz_feedback(history, quiz_answer, result, selected_model):
    question = history[-2]["content"] if len(history) >= 2 else ""
    return framework.record_quiz_feedback(question, quiz_answer, result, selected_model)


def mark_quiz_got_it(history, quiz_answer, selected_model):
    return record_quiz_feedback(history, quiz_answer, "Got it", selected_model)


def mark_quiz_needs_review(history, quiz_answer, selected_model):
    return record_quiz_feedback(history, quiz_answer, "Need review", selected_model)


model_selector = gr.Dropdown(CHAT_MODELS, value=DEFAULT_MODEL, label="Model")
mode_selector = gr.Dropdown(MODES, value="Answer", label="Mode")

with gr.Blocks() as demo:
    chatbot = gr.Chatbot()
    message = gr.Textbox(label="Ask about LLM Engineering")
    with gr.Row():
        model_selector.render()
        mode_selector.render()
    retrieved = gr.Dataframe(headers=RETRIEVED_HEADERS, interactive=False, label="Retrieved Context")
    gr.Markdown("## Study Memory")
    study_memory = gr.Dataframe(headers=MEMORY_HEADERS, value=framework.memory_rows, interactive=False)
    quiz_answer = gr.Textbox(label="Your Quiz Answer")
    with gr.Row():
        got_it = gr.Button("Got it")
        needs_review = gr.Button("Need review")
    message.submit(add_user_message, [message, chatbot], [message, chatbot]).then(
        stream_answer, [chatbot, model_selector, mode_selector], [chatbot, retrieved, study_memory]
    )
    got_it.click(mark_quiz_got_it, [chatbot, quiz_answer, model_selector], study_memory)
    needs_review.click(mark_quiz_needs_review, [chatbot, quiz_answer, model_selector], study_memory)
    gr.Markdown("## Evaluation Results")
    refresh = gr.Button("Refresh evaluation results")
    summary = gr.Dataframe(
        headers=["model", "runs", "avg_response_time_sec", "avg_answer_chars", "avg_top_similarity_score"],
        value=framework.eval_summary,
        interactive=False
    )
    dashboard = gr.Dataframe(headers=["metric", "value"], value=framework.eval_dashboard, interactive=False)
    recent = gr.Dataframe(headers=EVAL_HEADERS, value=framework.eval_rows, interactive=False)
    refresh.click(refresh_eval_tables, outputs=[summary, dashboard, recent])

if __name__ == "__main__":
    demo.launch(share=GRADIO_SHARE)
