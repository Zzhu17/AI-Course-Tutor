WEEK_2_NOTES = """
Week 2 of LLM Engineering focuses on turning model calls into useful AI apps.

Day 1: Frontier Model APIs
- Call models through Python APIs instead of only using chat UIs.
- Work with OpenAI-compatible message lists: system, user, and assistant.
- Compare OpenAI, Claude, Gemini, local Ollama, LangChain, and LiteLLM.
- Learn prompt caching and why stable prompt prefixes matter.

Day 2: Gradio UI
- Build simple web interfaces for Python functions.
- Use Gradio Interface, ChatInterface, Blocks, dropdowns, buttons, and streaming.
- Turn a text-generation function into a shareable prototype.

Day 3: Conversational AI
- Build a chatbot with message history.
- Convert Gradio history into model messages.
- Use a system prompt to define the assistant's role, style, and expertise.

Day 4: Tool Calling
- Give the model access to Python functions through tool definitions.
- Let the model request a function call, run the function in Python, then send the result back.
- Build an Airline AI Assistant that can look up ticket prices.
- Extend tools to handle multiple calls and database-backed values.

Day 5: Multimodal Assistant
- Combine chat, tools, images, audio, and Gradio Blocks.
- Generate destination images and audio responses.
- Understand how Gradio serves a frontend and calls Python backend callbacks.

End-of-week exercise:
- Build a full prototype with Gradio, streaming, system prompts, model switching, and optionally tools or audio.
"""


def course_context_for(message):
    text = message.lower()
    if "week 2" in text or "week2" in text or "gradio" in text or "tool" in text:
        return WEEK_2_NOTES
    return ""
