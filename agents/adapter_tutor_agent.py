from pathlib import Path

from config import ADAPTER_MODEL_NAME, FINETUNED_ADAPTER_PATH, FINETUNED_BASE_MODEL
from .tutor_agent import SYSTEM_PROMPT


class AdapterTutorAgent:
    def __init__(self, base_model=FINETUNED_BASE_MODEL, adapter_path=FINETUNED_ADAPTER_PATH):
        self.base_model = base_model
        self.adapter_path = Path(adapter_path)
        self._model = None
        self._tokenizer = None

    def stream(self, question, context):
        if not self.adapter_path.exists():
            yield (
                f"{ADAPTER_MODEL_NAME} is not available yet. Train or download a LoRA adapter at "
                f"{self.adapter_path}, or choose an Ollama model."
            )
            return

        try:
            reply = self.generate(question, context)
        except ImportError:
            reply = "Fine-tuned adapter inference requires torch, transformers, peft, and bitsandbytes."
        except Exception as exc:
            reply = f"Fine-tuned adapter inference failed: {exc}"
        yield reply

    def generate(self, question, context):
        import torch
        from peft import PeftModel
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

        if self._model is None:
            tokenizer = AutoTokenizer.from_pretrained(self.base_model, trust_remote_code=True)
            tokenizer.pad_token = tokenizer.eos_token
            quant_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_quant_type="nf4",
            )
            base = AutoModelForCausalLM.from_pretrained(
                self.base_model,
                quantization_config=quant_config,
                device_map="auto",
                trust_remote_code=True,
            )
            self._model = PeftModel.from_pretrained(base, self.adapter_path)
            self._tokenizer = tokenizer

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": f"Retrieved course context:\n{context}"},
            {"role": "user", "content": question},
        ]
        prompt = self._tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        inputs = self._tokenizer(prompt, return_tensors="pt").to(self._model.device)
        with torch.no_grad():
            output_ids = self._model.generate(**inputs, max_new_tokens=300, do_sample=False)
        generated = output_ids[0, inputs["input_ids"].shape[1]:]
        return self._tokenizer.decode(generated, skip_special_tokens=True).strip()

