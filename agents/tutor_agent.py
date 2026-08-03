from openai import OpenAI

from config import OLLAMA_URL


SYSTEM_PROMPT = """
You are an AI Course Tutor for the LLM Engineering course.
Explain concepts clearly and guide the student step by step.
Keep answers concise unless the student asks for more detail.
Answer using the retrieved course context.
If the context is not enough, say what is missing.
Do not invent course details.
""".strip()


class TutorAgent:
    def __init__(self):
        self.client = OpenAI(api_key="ollama", base_url=OLLAMA_URL)

    def stream(self, question, history, model, context):
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.append({"role": "system", "content": f"Retrieved course context:\n{context}"})
        messages += history
        messages.append({"role": "user", "content": question})

        stream = self.client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=350,
            stream=True,
        )

        reply = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            reply += delta
            yield reply
