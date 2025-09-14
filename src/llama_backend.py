import typing as t
import ollama

Message = t.TypedDict("Message", {"role": str, "content": str})
Options = dict[str, t.Any]

# List of available local models from Ollama
def list_models() -> list[str]:
    """
    Return a sorted list of available local models from Ollama.
    """
    try:
        res = ollama.list()
        names: list[str] = []
        for m in res.get("models", []):
            name = m.get("name") or m.get("model")
            if name:
                names.append(name)
        return sorted(set(names))
    except Exception:
        return []

def stream_chat(
    messages: list[Message],
    model: str,
    options: t.Optional[Options] = None,
) -> t.Iterable[str]:
    """
    Stream assistant tokens from Ollama chat API as an iterator of strings,
    suitable for Streamlit's st.write_stream(...)
    """
    opts = options or {}
    try:
        # tip: for Llama 3.2 3B in Ollama, use model="llama3.2:3b"
        stream = ollama.chat(model=model, messages=messages, options=opts, stream=True)
        for part in stream:
            content = part.get("message", {}).get("content", "")
            if content:
                yield content
    except Exception as e:
        yield f"[Error] {type(e).__name__}: {e}"
