from openai import OpenAI

from config import OLLAMA_URL


SYSTEM_PROMPT = """
You are a Quiz Agent for an LLM Engineering course tutor.
Create one short quiz question from the retrieved course context.
Include a reference answer after the question.
Do not invent course details.
""".strip()


class QuizAgent:
    def __init__(self):
        self.client = OpenAI(api_key="ollama", base_url=OLLAMA_URL)

    def stream(self, question, model, context):
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": f"Retrieved course context:\n{context}"},
            {"role": "user", "content": f"Create one quiz question related to: {question}"},
        ]

        stream = self.client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=220,
            stream=True,
        )

        reply = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            reply += delta
            yield reply
