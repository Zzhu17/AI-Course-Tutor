import argparse
import json
from pathlib import Path

import torch
from datasets import Dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer


TARGET_MODULES = ["q_proj", "k_proj", "v_proj", "o_proj"]


def load_examples(path):
    rows = []
    with Path(path).open(encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            item = json.loads(line)
            messages = item.get("messages")
            if not messages or [m.get("role") for m in messages] != ["system", "user", "assistant"]:
                raise ValueError(f"Invalid chat example at line {line_number}")
            rows.append(item)
    return rows


def build_dataset(rows, tokenizer):
    records = []
    for row in rows:
        text = tokenizer.apply_chat_template(
            row["messages"],
            tokenize=False,
            add_generation_prompt=False,
        )
        records.append({"text": text})
    return Dataset.from_list(records)


def main():
    parser = argparse.ArgumentParser(description="QLoRA fine-tuning for AI Course Tutor tone.")
    parser.add_argument("--data", default="fine_tuning/tutor_sft_examples.jsonl")
    parser.add_argument("--base-model", default="Qwen/Qwen2.5-1.5B-Instruct")
    parser.add_argument("--output-dir", default="fine_tuning/outputs/course-tutor-qwen-lora")
    parser.add_argument("--epochs", type=float, default=3)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--grad-accum", type=int, default=4)
    parser.add_argument("--max-length", type=int, default=768)
    parser.add_argument("--learning-rate", type=float, default=2e-4)
    parser.add_argument("--lora-r", type=int, default=16)
    parser.add_argument("--lora-alpha", type=int, default=32)
    parser.add_argument("--val-size", type=int, default=5)
    parser.add_argument("--wandb", action="store_true")
    parser.add_argument("--push-to-hub", action="store_true")
    parser.add_argument("--hub-model-id")
    args = parser.parse_args()

    rows = load_examples(args.data)
    if len(rows) <= args.val_size:
        raise ValueError("Need more training examples than validation examples.")

    tokenizer = AutoTokenizer.from_pretrained(args.base_model, trust_remote_code=True)
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    dataset = build_dataset(rows, tokenizer).train_test_split(
        test_size=args.val_size,
        shuffle=True,
        seed=42,
    )

    use_bf16 = torch.cuda.is_available() and torch.cuda.get_device_capability()[0] >= 8
    quant_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16 if use_bf16 else torch.float16,
        bnb_4bit_quant_type="nf4",
    )

    model = AutoModelForCausalLM.from_pretrained(
        args.base_model,
        quantization_config=quant_config,
        device_map="auto",
        trust_remote_code=True,
    )
    model.config.use_cache = False

    lora_config = LoraConfig(
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=TARGET_MODULES,
    )

    trainer_args = {
        "output_dir": args.output_dir,
        "num_train_epochs": args.epochs,
        "per_device_train_batch_size": args.batch_size,
        "per_device_eval_batch_size": 1,
        "gradient_accumulation_steps": args.grad_accum,
        "learning_rate": args.learning_rate,
        "lr_scheduler_type": "cosine",
        "warmup_ratio": 0.05,
        "optim": "paged_adamw_32bit",
        "logging_steps": 1,
        "eval_strategy": "epoch",
        "save_strategy": "epoch",
        "dataset_text_field": "text",
        "max_length": args.max_length,
        "packing": False,
        "bf16": use_bf16,
        "fp16": not use_bf16,
        "report_to": "wandb" if args.wandb else "none",
        "push_to_hub": args.push_to_hub,
    }
    if args.hub_model_id:
        trainer_args["hub_model_id"] = args.hub_model_id

    trainer = SFTTrainer(
        model=model,
        args=SFTConfig(**trainer_args),
        train_dataset=dataset["train"],
        eval_dataset=dataset["test"],
        peft_config=lora_config,
    )
    trainer.train()
    trainer.save_model(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)
    print(f"Saved LoRA adapter to {args.output_dir}")


if __name__ == "__main__":
    main()
