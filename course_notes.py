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
    {
        "id": "week6-day1",
        "week": 6,
        "day": 1,
        "title": "Price Prediction Data Curation",
        "content": """
Week 6 Day 1 starts The Price Is Right capstone project. The task is to predict
product prices from scraped Amazon product data. Students focus on data
curation, cleaning, deduplication, train/validation/test splits, and avoiding
data leakage. The core project lesson is that model quality depends heavily on
clear labels, reliable inputs, and honest evaluation splits.
""".strip(),
    },
    {
        "id": "week6-day2",
        "week": 6,
        "day": 2,
        "title": "LLM Data Preprocessing",
        "content": """
Week 6 Day 2 uses an LLM as a preprocessing tool. Product metadata is rewritten
into cleaner product summaries before prediction models use it. This is not
fine-tuning the LLM; it is using an LLM to improve the dataset. The engineering
idea is that LLMs can help structure messy text before traditional ML, neural
networks, or other LLM approaches consume it.
""".strip(),
    },
    {
        "id": "week6-day3",
        "week": 6,
        "day": 3,
        "title": "Baselines and Traditional ML",
        "content": """
Week 6 Day 3 builds baselines for price prediction. Students compare simple
approaches, traditional machine learning, and task-specific metrics such as
average absolute error. The key lesson is that traditional ML can outperform
LLMs on structured prediction tasks, so AI engineers should evaluate simple
baselines before choosing a more complex model.
""".strip(),
    },
    {
        "id": "week6-day4",
        "week": 6,
        "day": 4,
        "title": "Neural Networks and Frontier LLM Baselines",
        "content": """
Week 6 Day 4 compares human guesses, neural networks, and frontier LLMs on the
same price prediction task. Students examine generalization, held-out test
performance, and the difference between convincing outputs and measurable
accuracy. The practical lesson is to compare model families with the same
metric instead of assuming the newest LLM is best.
""".strip(),
    },
    {
        "id": "week6-day5",
        "week": 6,
        "day": 5,
        "title": "Frontier Fine-Tuning Results",
        "content": """
Week 6 Day 5 fine-tunes a frontier model on price prediction examples and
analyzes the result. The important conclusion is that fine-tuning is not magic:
it may improve behavior, format, or narrow skills, but it does not guarantee
better business metrics. For changing knowledge, RAG is usually a better fit;
for stable tone and repeated behavior, fine-tuning may be useful.
""".strip(),
    },
    {
        "id": "week7-day1",
        "week": 7,
        "day": 1,
        "title": "LoRA and QLoRA Foundations",
        "content": """
Week 7 Day 1 introduces open-source fine-tuning with LoRA and QLoRA. LoRA
freezes the base model and trains small adapter matrices. Quantization loads the
base model in lower precision such as 8-bit or 4-bit to reduce GPU memory.
QLoRA combines a 4-bit base model with trainable LoRA adapters so students can
fine-tune open models more cheaply.
""".strip(),
    },
    {
        "id": "week7-day2",
        "week": 7,
        "day": 2,
        "title": "Base Model Evaluation",
        "content": """
Week 7 Day 2 evaluates an unfine-tuned base model before training. Product price
prediction examples are converted into prompt/completion format, the base model
generates short completions, and an evaluator extracts numeric prices to measure
error. The baseline shows how much fine-tuning must improve before it is worth
the extra training complexity.
""".strip(),
    },
    {
        "id": "week7-day3",
        "week": 7,
        "day": 3,
        "title": "QLoRA Supervised Fine-Tuning",
        "content": """
Week 7 Day 3 runs supervised fine-tuning with Hugging Face Transformers, PEFT,
bitsandbytes, and TRL SFTTrainer. Students configure LoRA rank, alpha, dropout,
target modules, batch size, learning rate, sequence length, optimizer, and
training epochs. Weights and Biases can track training progress, and adapters
can be pushed to Hugging Face Hub.
""".strip(),
    },
    {
        "id": "week7-day4",
        "week": 7,
        "day": 4,
        "title": "Understanding Fine-Tuning Results",
        "content": """
Week 7 Day 4 focuses on reading fine-tuning results. Training loss, validation
loss, learning rate, token accuracy, checkpoints, and overfitting signals are
reviewed. The validation set is used to choose a promising checkpoint, while the
test set must be saved for final evaluation. Lower training loss alone does not
prove the model is better.
""".strip(),
    },
    {
        "id": "week7-day5",
        "week": 7,
        "day": 5,
        "title": "Fine-Tuned Model Evaluation",
        "content": """
Week 7 Day 5 loads a base model with a LoRA adapter using PeftModel and evaluates
the fine-tuned model on a held-out test set. Students compare base model error,
fine-tuned model error, human baselines, and frontier model baselines. The key
engineering lesson is that a smaller open-source model can beat a general model
on a narrow task when data, training, and evaluation are aligned.
""".strip(),
    },
    {
        "id": "week8-day1",
        "week": 8,
        "day": 1,
        "title": "Modal Deployment and Specialist Agent",
        "content": """
Week 8 Day 1 deploys a fine-tuned pricing model with Modal. Students learn local
versus remote execution, Modal functions and classes, GPU configuration,
Hugging Face secrets, deployed apps, ephemeral apps, cold starts, warm
containers, and volumes for model cache. The first SpecialistAgent wraps the
remote fine-tuned model as a reusable pricing component.
""".strip(),
    },
    {
        "id": "week8-day2",
        "week": 8,
        "day": 2,
        "title": "RAG Pricer and Ensemble Agent",
        "content": """
Week 8 Day 2 builds a RAG pricing agent over a large scraped product dataset.
SentenceTransformer embeddings and Chroma retrieve similar products, frontier
LLMs estimate prices with retrieved context, and a neural network plus a
specialist fine-tuned model provide additional estimates. EnsembleAgent combines
multiple model outputs to make a stronger prediction.
""".strip(),
    },
    {
        "id": "week8-day3",
        "week": 8,
        "day": 3,
        "title": "Structured Outputs, ScannerAgent, and MessagingAgent",
        "content": """
Week 8 Day 3 introduces structured outputs and notification agents. ScannerAgent
fetches scraped deals, cleans HTML, builds prompts, and asks an LLM to return
structured DealSelection data. MessagingAgent sends user notifications through
Pushover. The engineering lesson is that agent systems need reliable schemas,
not just free-form text.
""".strip(),
    },
    {
        "id": "week8-day4",
        "week": 8,
        "day": 4,
        "title": "Tool Calling and Autonomous Planning",
        "content": """
Week 8 Day 4 demonstrates agentic AI with tool calling. The LLM is given tools
such as scanning for bargains, estimating true value, and notifying the user.
The Python app executes the selected tool calls and returns results to the LLM
inside a planning loop. The course contrasts fixed workflows with autonomous
planning and explains why deterministic systems are often safer for early apps.
""".strip(),
    },
    {
        "id": "week8-day5",
        "week": 8,
        "day": 5,
        "title": "Final Agent App with UI, Memory, and Autonomy",
        "content": """
Week 8 Day 5 assembles the final agent application. A Gradio UI displays found
deals, logs, vector database visualization, and user actions. DealAgentFramework
coordinates scanner, pricer, ensemble, planner, messenger, memory, background
threads, and timers. The big lesson is how to turn individual AI components into
a product-like multi-agent system with memory and repeated operation.
""".strip(),
    },
]
