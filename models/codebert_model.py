from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


tokenizer = AutoTokenizer.from_pretrained(
    "Salesforce/codet5-small"
)

model = AutoModelForSeq2SeqLM.from_pretrained(
    "Salesforce/codet5-small"
)


def explain_code(code):

    prompt = f"Explain this Python code:\n{code}"

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        **inputs,
        max_length=100
    )

    explanation = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return explanation