# Llama Streamlit Chat (Local, Streaming)

A minimal Streamlit chat UI that talks to a lightweight local Llama model (e.g., `llama3.2:3b`) via Ollama, with streaming responses.

## Features

- Local-only inference with Ollama
- Streaming assistant replies in the chat UI
- Model selection, temperature, and system prompt controls
- Clear chat and session persistence

<img src="assets/chat.png" alt="Chatbot " />

## Prerequisites

- Windows 10/11
- Python 3.9–3.12 recommended
- Ollama installed and running locally

Install Ollama (Windows):

- Download and install: https://ollama.com/download
- After install, ensure the service is running. You can test:
  ```powershell
  ollama --version
  ollama list
  ```

Pull a lightweight model (example):

```powershell
ollama pull llama3.2:3b
```

Test the model:

```powershell
ollama run llama3.2:3b "Hello"
```

## Project Structure

```
llama-streamlit-chat
├── src
│   ├── streamlit_frontend_streaming.py  # Streamlit app UI
│   ├── llama_backend.py                 # Backend bridge to Ollama (list_models, stream_chat)
│   └── types
│       └── index.py                     # Optional types/interfaces
├── requirements.txt                     # Pinned runtime dependencies
└── README.md                            # This file
```

## Setup

1. Create and activate a virtual environment (PowerShell):

```powershell
cd d:\gen-ai\llama-streamlit-chat
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Ensure an Ollama model is available:

```powershell
ollama pull llama3.2:3b
```

4. Run the Streamlit app:

```powershell
streamlit run src/streamlit_frontend_streaming.py
```

The app will open in your browser. Select a model from the sidebar (the list is populated from Ollama), adjust temperature, optionally set a system prompt, and start chatting.

## How it Works

- Frontend (`streamlit_frontend_streaming.py`):

  - Renders chat UI and sidebar settings.
  - Streams responses using `st.write_stream(...)`.
  - Maintains `st.session_state["message_history"]`.

- Backend (`llama_backend.py`):
  - `list_models()` reads models available in Ollama.
  - `stream_chat(messages, model, options)` calls Ollama’s chat API and yields tokens for streaming.

Make sure your `llama_backend.py` uses the `ollama` Python client to stream tokens. For example, it should yield text chunks that `st.write_stream` can consume.

## Model Management (Ollama)

- List models:
  ```powershell
  ollama list
  ```
- Pull a new model:
  ```powershell
  ollama pull llama3.2:3b
  ```
- Remove a model:
  ```powershell
  ollama rm <model-name>
  ```

## Troubleshooting

- Ollama not running:
  - Start it from the desktop app or run:
    ```powershell
    ollama serve
    ```
- No models in the dropdown:
  - Pull at least one model:
    ```powershell
    ollama pull llama3.2:3b
    ```
- Streaming not working:
  - Ensure you’re on Streamlit 1.36+ and your backend yields token chunks.

## License

MIT
