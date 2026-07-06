from openai import OpenAI
import gradio as gr
from course_notes import course_context_for

MODEL = "llama3.2"

ollama = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1"
)

SYSTEM_PROMPT = """
You are an AI Course Tutor for the LLM Engineering course.
Explain concepts clearly and guide the student step by step.
Keep answers concise unless the student asks for more detail.
"""

def chat(message, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    context = course_context_for(message)
    if context:
        messages.append({"role": "system", "content": f"Relevant course notes:\n{context}"})
    messages += history
    messages.append({"role": "user", "content": message})

    stream = ollama.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    reply = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        reply += delta
        yield reply

demo = gr.ChatInterface(fn=chat)

if __name__ == "__main__":
    demo.launch()
