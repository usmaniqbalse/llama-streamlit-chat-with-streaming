import streamlit as st
from llama_backend import stream_chat, list_models

st.set_page_config(page_title="Local Llama Chat (Streaming)", page_icon="🤖")

# Sidebar controls
with st.sidebar:
    st.title("Settings")
    available_models = list_models()
    default_model = "llama3.2:3b"
    model_choices = sorted(set(available_models + [default_model])) or [default_model]

    model_name = st.selectbox(
        "Model",
        options=model_choices,
        index=(model_choices.index(default_model) if default_model in model_choices else 0),
        help="Models managed by Ollama. Use `ollama pull <model>` to add more.",
    )
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.05)
    system_prompt = st.text_area(
        "System Prompt (optional)",
        value="You are a concise assistant.",
        help="Sets the assistant's behavior.",
    )
    if st.button("Clear chat", use_container_width=True):
        st.session_state.pop("message_history", None)
        st.rerun()

st.title("Local Llama Chat (Streaming)")

# Notice if Ollama model list is empty
if not available_models:
    st.info(
        "No local models detected from Ollama. Pull one first, e.g.: "
        "`ollama pull llama3.2:3b`"
    )

# Session state for conversation
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# Display existing conversation
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type here")

if user_input:
    # Append and render user message
    st.session_state["message_history"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Build full message context for the backend
    messages = []
    if system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt.strip()})
    messages.extend(st.session_state["message_history"])

    # Stream assistant reply
    with st.chat_message("assistant"):
        ai_text = st.write_stream(
            stream_chat(
                messages=messages,
                model=model_name,
                options={"temperature": float(temperature)},
            )
        )

    # Save assistant message to history
    st.session_state["message_history"].append({"role": "assistant", "content": ai_text})