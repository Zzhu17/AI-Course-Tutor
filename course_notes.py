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

WEEK_3_NOTES = """
Week 3 of LLM Engineering focuses on understanding how models run and how to use Hugging Face tooling.

Day 1: Google Colab
- Use Colab as a cloud notebook with optional GPU access.
- Learn practical Colab habits: check runtime resources, reconnect after runtime resets, and manage secrets.
- Connect to Hugging Face with an HF token for gated models and model downloads.

Day 2: Hugging Face Pipelines
- Use the high-level Transformers pipeline API for inference tasks.
- Create a pipeline with pipeline(task, model=..., device=...) and call it like a function.
- Understand the difference between training/fine-tuning and inference.
- Explore tasks such as text generation, classification, translation, summarization, image generation, and audio processing.

Day 3: Tokenizers
- Learn that LLMs do not receive raw text directly.
- Text is split into tokens, tokens become token IDs, and the model predicts the next token ID.
- Different tokenizers split the same text differently.
- Chat templates convert message lists into the prompt format expected by instruct models.

Day 4: Models
- Look below pipelines at AutoTokenizer, model objects, PyTorch, and Transformer architecture.
- Understand embeddings as the step that maps token IDs into high-dimensional vectors.
- Use model.generate for inference and TextStreamer for streaming output.
- Notice model size, quantization, and hardware requirements.

Day 5: Meeting Minutes Product
- Build a practical workflow: audio file -> transcription -> analysis -> meeting minutes.
- Compare open-source transcription with API-based transcription.
- Generate summaries, action items, and structured meeting notes from transcript text.
"""

WEEK_4_NOTES = """
Week 4 of LLM Engineering focuses on model selection, leaderboards, task-specific evaluation, and code generation as an evaluation lab.

Day 1: Model Selection and Benchmarks
- Do not ask which LLM is best in general; ask which model best fits the task and constraints.
- Compare open-source vs closed-source models, chat vs reasoning models, context window, cost, latency, speed, rate limits, privacy, deployment, and license.
- Use benchmarks to shortlist candidates, not to make the final decision.

Day 2: LLM Leaderboards
- Learn how to read leaderboards such as Artificial Analysis, Vellum, Hugging Face, LiveBench, SEAL, and LM Arena.
- Compare intelligence, cost, speed, latency, context window, and human preference.
- Understand that speed means output tokens per second, while latency means time to first token.
- Use leaderboards as a screening tool before task-specific evaluation.

Day 3: Frontier Model Code Generation
- Use frontier models to port Python code into high-performance C++.
- Build a loop: Python input -> model-generated C++ -> compile -> run -> compare output and speed.
- Evaluate generated artifacts by whether they compile, preserve correctness, and improve runtime.
- Practice the AI project workflow: Understand, Prepare, Select, Customize, Productionize.

Day 4: Open-Source Code Generation
- Repeat the Python to C++ task with open-source or open-weight models.
- Use Ollama for local models and providers such as Groq or OpenRouter for hosted open models.
- Add Gradio UI so users can choose models and compare outputs.
- Learn that open-source models may be good enough depending on privacy, cost, speed, and deployment needs.

Day 5: Evals and Harder Code Generation
- Evals answer how to prove one model or solution is better for a task.
- Separate model-centric metrics from business-centric metrics.
- Model-centric metrics include loss, cross-entropy, perplexity, accuracy, precision, recall, F1, and confusion matrix.
- Business-centric metrics include ROI, customer satisfaction, retention, conversion rate, cost saving, and speedup.
- Use harder code generation tasks, such as Python to Rust, to stress-test model quality.
"""


def course_context_for(message):
    text = message.lower()
    notes = []
    if "week 2" in text or "week2" in text or "gradio" in text or "tool" in text or "streaming" in text:
        notes.append(WEEK_2_NOTES)
    if "week 3" in text or "week3" in text or "colab" in text or "hugging face" in text or "pipeline" in text or "token" in text or "tokenizer" in text or "meeting minutes" in text:
        notes.append(WEEK_3_NOTES)
    if "week 4" in text or "week4" in text or "model selection" in text or "leaderboard" in text or "benchmark" in text or "eval" in text or "metric" in text or "code generation" in text:
        notes.append(WEEK_4_NOTES)
    return "\n\n".join(notes)
