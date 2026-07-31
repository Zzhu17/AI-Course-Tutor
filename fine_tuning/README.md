# Week 7 Open-Source Fine-Tuning

This folder fine-tunes tutor behavior, not course knowledge.

RAG should remain responsible for course facts. LoRA fine-tuning should make the model more consistent in tone, structure, correction style, and project-oriented explanations.

## Files

```text
tutor_sft_examples.jsonl      # 50 chat-format SFT examples
tutor_tone.md                 # target behavior
evaluation_rubric.md          # manual scoring rubric
train_qlora.py                # Week 7 style QLoRA training script
generate_with_adapter.py      # quick adapter inference test
```

## Recommended Base Model

The default model is:

```text
Qwen/Qwen2.5-1.5B-Instruct
```

This avoids gated Llama access and is small enough for a first Colab experiment. You can switch to another open model later, but the LoRA adapter must always be trained for the same base model you use at inference.

## Colab Setup

Use a GPU runtime, then run from the project root:

```bash
pip install -r requirements-finetune.txt
hf auth login
```

Optional W&B tracking:

```bash
wandb login
```

## Train

```bash
python fine_tuning/train_qlora.py
```

With W&B:

```bash
python fine_tuning/train_qlora.py --wandb
```

Push the adapter to Hugging Face Hub:

```bash
python fine_tuning/train_qlora.py \
  --push-to-hub \
  --hub-model-id Zzhu17/course-tutor-qwen-lora
```

The local adapter is saved to:

```text
fine_tuning/outputs/course-tutor-qwen-lora
```

## Test The Adapter

```bash
python fine_tuning/generate_with_adapter.py "What is the difference between RAG and fine-tuning?"
```

## Evaluation

Compare base model vs adapter model using the questions in `evaluation_rubric.md`.

Score each answer from 1 to 5 on:

- tone consistency
- pedagogical structure
- correction quality
- groundedness
- conciseness

The adapter is useful only if it improves tutor behavior without making the model invent course facts.
