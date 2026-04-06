import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# Load model once
tokenizer = AutoTokenizer.from_pretrained("bigcode/starcoder")
model = AutoModelForCausalLM.from_pretrained("bigcode/starcoder")

def get_ai_suggestions(file_path):
    try:
        with open(file_path, "r") as f:
            code = f.read()

        prompt = f"Review this PHP code and give suggestions:\n{code}"

        inputs = tokenizer(prompt, return_tensors="pt")
        outputs = model.generate(**inputs, max_new_tokens=200)
        suggestion = tokenizer.decode(outputs[0], skip_special_tokens=True)

        return suggestion

    except Exception as e:
        return f"AI error: {e}"