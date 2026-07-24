COURSE_DOCUMENTS = [
    {
        "id": "week2-day1",
        "week": 2,
        "day": 1,
        "title": "Frontier Model APIs",
        "content": """
Week 2 Day 1 focuses on calling frontier and local models through Python APIs.
Students work with OpenAI-compatible chat messages, system/user/assistant roles,
OpenAI, Claude, Gemini, Ollama, LiteLLM, LangChain, and prompt caching.
The key idea is moving from chat UI usage to programmatic model calls.
""".strip(),
    },
    {
        "id": "week2-day2",
        "week": 2,
        "day": 2,
        "title": "Gradio UI",
        "content": """
Week 2 Day 2 introduces Gradio for building simple AI web interfaces.
Students use Interface, ChatInterface, Blocks, dropdowns, buttons, authentication,
and streaming. The main project direction is turning a text generation function
or brochure generator into an interactive prototype.
""".strip(),
    },
    {
        "id": "week2-day3",
        "week": 2,
        "day": 3,
        "title": "Conversational AI",
        "content": """
Week 2 Day 3 builds a chatbot with message history. The core pattern is taking
the user message and Gradio history, converting them into model messages, adding
a system prompt, and returning a response. Prompting controls the assistant role,
style, expertise, and behavior.
""".strip(),
    },
    {
        "id": "week2-day4",
        "week": 2,
        "day": 4,
        "title": "Tool Calling",
        "content": """
Week 2 Day 4 introduces tool calling through an Airline AI Assistant. The model
can request a Python function call, such as get_ticket_price, then the app runs
the function and sends the result back to the model. The lesson covers tool
schemas, multiple tool calls, and database-backed values.
""".strip(),
    },
    {
        "id": "week2-day5",
        "week": 2,
        "day": 5,
        "title": "Multimodal Assistant",
        "content": """
Week 2 Day 5 extends the Airline AI Assistant with multimodal output. The app
combines chat, tool calls, generated images, audio responses, and Gradio Blocks.
The end-of-week exercise asks for a full prototype with Gradio, streaming,
system prompts, model switching, and optionally tools or audio.
""".strip(),
    },
    {
        "id": "week3-day1",
        "week": 3,
        "day": 1,
        "title": "Google Colab",
        "content": """
Week 3 Day 1 introduces Google Colab as a cloud notebook with optional GPU
access. Students learn practical Colab habits, checking runtime resources,
recovering from runtime resets, and storing Hugging Face tokens as secrets for
gated model access.
""".strip(),
    },
    {
        "id": "week3-day2",
        "week": 3,
        "day": 2,
        "title": "Hugging Face Pipelines",
        "content": """
Week 3 Day 2 introduces the high-level Hugging Face pipeline API for inference.
A pipeline is created for a task and called like a function. Students compare
training or fine-tuning with inference, and explore tasks such as generation,
classification, translation, summarization, image generation, and audio.
""".strip(),
    },
    {
        "id": "week3-day3",
        "week": 3,
        "day": 3,
        "title": "Tokenizers",
        "content": """
Week 3 Day 3 explains tokenizers. LLMs do not receive raw text directly: text is
split into tokens, tokens become token IDs, and the model predicts the next token
ID. Different tokenizers split the same text differently. Chat templates convert
message lists into the prompt format expected by instruct models.
""".strip(),
    },
    {
        "id": "week3-day4",
        "week": 3,
        "day": 4,
        "title": "Models",
        "content": """
Week 3 Day 4 looks below pipelines at AutoTokenizer, model objects, PyTorch, and
Transformer architecture. Embeddings map token IDs into high-dimensional vectors.
Students use model.generate and TextStreamer, and notice model size,
quantization, and hardware requirements.
""".strip(),
    },
    {
        "id": "week3-day5",
        "week": 3,
        "day": 5,
        "title": "Meeting Minutes Product",
        "content": """
Week 3 Day 5 builds a meeting minutes workflow. The product takes an audio file,
transcribes it, analyzes the transcript, and produces meeting minutes with action
items. It compares open-source transcription with API-based transcription.
""".strip(),
    },
    {
        "id": "week4-day1",
        "week": 4,
        "day": 1,
        "title": "Model Selection and Benchmarks",
        "content": """
Week 4 Day 1 teaches model selection. The right question is not which LLM is best
in general, but which model fits the task and constraints. Important dimensions
include open-source versus closed-source, chat versus reasoning models, context
window, cost, latency, speed, rate limits, privacy, deployment, and license.
Benchmarks shortlist candidates but do not make the final decision.
""".strip(),
    },
    {
        "id": "week4-day2",
        "week": 4,
        "day": 2,
        "title": "LLM Leaderboards",
        "content": """
Week 4 Day 2 explains leaderboards such as Artificial Analysis, Vellum, Hugging
Face, LiveBench, SEAL, and LM Arena. Students compare intelligence, cost, speed,
latency, context window, and human preference. Speed is output tokens per second;
latency is time to first token. Leaderboards are screening tools before
task-specific evaluation.
""".strip(),
    },
    {
        "id": "week4-day3",
        "week": 4,
        "day": 3,
        "title": "Frontier Model Code Generation",
        "content": """
Week 4 Day 3 uses frontier models to port Python into high-performance C++.
The engineering loop is Python input, model-generated C++, compile, run, compare
output, and measure speed. Generated code is evaluated by compilation success,
correctness, and runtime improvement.
""".strip(),
    },
    {
        "id": "week4-day4",
        "week": 4,
        "day": 4,
        "title": "Open-Source Code Generation",
        "content": """
Week 4 Day 4 repeats the Python to C++ task with open-source and open-weight
models. Ollama runs local models, while Groq or OpenRouter can host open models.
The Gradio UI lets users choose models and compare outputs. Open-source models
may be good enough depending on privacy, cost, speed, and deployment needs.
""".strip(),
    },
    {
        "id": "week4-day5",
        "week": 4,
        "day": 5,
        "title": "Evals and Harder Code Generation",
        "content": """
Week 4 Day 5 focuses on evals. Evals prove whether one model or solution is
better for a task. Model-centric metrics include loss, cross-entropy, perplexity,
accuracy, precision, recall, F1, and confusion matrix. Business-centric metrics
include ROI, customer satisfaction, conversion rate, cost saving, and speedup.
Harder Python to Rust code generation stress-tests model quality.
""".strip(),
    },
    {
        "id": "week5-day1",
        "week": 5,
        "day": 1,
        "title": "Simple RAG",
        "content": """
Week 5 Day 1 introduces RAG through a simple expert knowledge worker for
Insurellm. The first version uses a brute-force retrieval approach: load company
documents, find relevant context with simple matching, put that context into the
prompt, and ask the model to answer. The goal is accurate, low-cost question
answering over private business knowledge.
""".strip(),
    },
    {
        "id": "week5-day2",
        "week": 5,
        "day": 2,
        "title": "Chunking, Embeddings, and Vector Database",
        "content": """
Week 5 Day 2 builds the real RAG foundation. Documents are divided into chunks,
chunks are encoded into embedding vectors, and the vectors are stored in Chroma.
At query time, semantic similarity retrieves chunks that are close to the user's
question. The lesson also visualizes vectors to show how semantic search works.
""".strip(),
    },
    {
        "id": "week5-day3",
        "week": 5,
        "day": 3,
        "title": "LangChain RAG Pipeline",
        "content": """
Week 5 Day 3 connects the vector store to a full RAG question-answering pipeline.
A retriever fetches relevant chunks from Chroma, the chunks become context in the
system prompt, and the LLM answers using that context. The key separation is that
the retriever finds information while the LLM writes the answer.
""".strip(),
    },
    {
        "id": "week5-day4",
        "week": 5,
        "day": 4,
        "title": "RAG Evaluation",
        "content": """
Week 5 Day 4 focuses on RAG evals. RAG can fail because retrieval returns the
wrong chunks, or because the answer model uses good chunks poorly. Retrieval is
evaluated with metrics such as MRR, nDCG, and keyword coverage. Answer quality is
evaluated with accuracy, completeness, and relevance.
""".strip(),
    },
    {
        "id": "week5-day5",
        "week": 5,
        "day": 5,
        "title": "Advanced RAG",
        "content": """
Week 5 Day 5 covers advanced RAG techniques. The pipeline can avoid LangChain for
more control, use an LLM to create more sensible chunks, preprocess documents so
they retrieve better, rewrite user queries for better search, and rerank
retrieved chunks before answering.
""".strip(),
    },
]
