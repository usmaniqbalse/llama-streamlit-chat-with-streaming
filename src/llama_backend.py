import typing as t

import ollama
from transformers import AutoModelForCausalLM, AutoTokenizer

Message = t.TypedDict("Message", {"role": str, "content": str})
Options = t.Dict[str, t.t.Any]


def load_model():
    model_name = "Llama-3.2:3b"  # Replace with the actual model name if different
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    return model, tokenizer


def generate_response(user_input, model, tokenizer):
    inputs = tokenizer.encode(user_input, return_tensors="pt")
    output = model.generate(inputs, max_length=150, num_return_sequences=1, do_sample=True)

    for token in output[0]:
        yield tokenizer.decode(token)


def list_models() -> t.List[str]:
    """
    Return a sorted list of available local models from Ollama.
    """
    try:
        res = ollama.list()
        names: t.List[str] = []
        for m in res.get("models", []):
            # Some versions expose 'name', others 'model'
            name = m.get("name") or m.get("model")
            if name:
                names.append(name)
        return sorted(set(names))
    except Exception:
        # Silent fallback to allow UI to still render with default
        return []


def stream_chat(
    messages: t.List[Message],
    model: str,
    options: t.Optional[Options] = None,
) -> t.Iterable[str]:
    """
    Stream assistant tokens from Ollama chat API as an iterator of strings,
    suitable for Streamlit's st.write_stream(...)
    """
    opts = options or {}
    try:
        stream = ollama.chat(model=model, messages=messages, options=opts, stream=True)
        for part in stream:
            content = part.get("message", {}).get("content", "")
            if content:
                yield content
    except Exception as e:
        # Surface a concise error to the UI without crashing the app
        yield f"[Error] {type(e).__name__}: {e}"


# Example usage
# model, tokenizer = load_model()
# for response in generate_response("Hello, how are you?", model, tokenizer):
#     print(response)