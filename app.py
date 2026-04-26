"""
AIVerse Simple RAG Chat UI

Run:
    python app.py

Then open the local Gradio URL printed in the terminal.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

from src.rag_core import (
    SimpleRAGIndex,
    build_chunks,
    format_context,
    format_sources,
    load_documents,
)

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "AIVerse Simple RAG")
APP_URL = os.getenv("APP_URL", "https://aiverse.school")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")

DATA_DIR = os.getenv("RAG_DATA_DIR", "data/sample_docs")
TOP_K = int(os.getenv("RAG_TOP_K", "4"))
CHUNK_SIZE = int(os.getenv("RAG_CHUNK_SIZE", "900"))
CHUNK_OVERLAP = int(os.getenv("RAG_CHUNK_OVERLAP", "150"))
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")


def create_openrouter_client() -> OpenAI:
    """Create an OpenAI-compatible client configured for OpenRouter."""
    if not OPENROUTER_API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is missing. Create a .env file from .env.example and paste your key."
        )

    return OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1",
        default_headers={
            "HTTP-Referer": APP_URL,
            "X-Title": APP_NAME,
        },
    )


print("Loading documents...")
documents = load_documents(DATA_DIR)

print("Creating chunks...")
chunks = build_chunks(documents, chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)

print(f"Building local embedding index with {len(chunks)} chunks...")
rag_index = SimpleRAGIndex(chunks, embedding_model=EMBEDDING_MODEL)

SYSTEM_PROMPT = """You are an AIVerse RAG assistant for a classroom lab.
Answer using only the retrieved context.
If the context does not contain the answer, say you do not have enough information.
Cite supporting chunks inline using [1], [2], etc.
Keep the answer clear, practical, and beginner friendly."""


def build_messages(question: str, history: List[Dict[str, str]], context: str) -> List[Dict[str, str]]:
    """Build the OpenRouter chat messages."""
    messages: List[Dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Keep only the most recent turns so the prompt stays small.
    safe_history = history[-6:] if history else []
    for item in safe_history:
        role = item.get("role")
        content = item.get("content", "")
        if role in {"user", "assistant"} and content:
            messages.append({"role": role, "content": content})

    user_prompt = f"""Question:
{question}

Retrieved context:
{context}

Instructions:
- Answer the question using the retrieved context.
- Add citations like [1] or [2] after claims.
- If the answer is not in the context, say so clearly.
"""
    messages.append({"role": "user", "content": user_prompt})
    return messages


def rag_chat(message: str, history: List[Dict[str, str]]):
    """Gradio generator function that streams the RAG answer."""
    if not message or not message.strip():
        yield "Please type a question."
        return

    try:
        results = rag_index.search(message, top_k=TOP_K)
        context = format_context(results)
        sources = format_sources(results)
        client = create_openrouter_client()
        messages = build_messages(message, history, context)

        stream = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=messages,
            temperature=0.2,
            stream=True,
        )

        partial = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            if delta:
                partial += delta
                yield partial

        final_answer = partial.strip() or "No response was returned by the model."
        final_answer += "\n\n---\n**Retrieved sources**\n" + sources
        yield final_answer

    except Exception as exc:
        yield (
            "Something went wrong while running the RAG app.\n\n"
            f"**Error:** `{type(exc).__name__}: {exc}`\n\n"
            "Check that your `.env` file has a valid `OPENROUTER_API_KEY`, "
            "dependencies are installed, and the internet connection is working."
        )


# Build document info for display
doc_info = "### 📄 Loaded Documents\n\n"
for doc in documents:
    doc_info += f"- **{doc.source}** ({len(doc.text):,} characters)\n"

description = f"""
# {APP_NAME}

Ask questions about the documents in `{DATA_DIR}`.

{doc_info}

This demo uses:
- local sentence-transformer embeddings for retrieval
- NumPy cosine similarity for a small in-memory vector index
- OpenRouter for the final LLM answer
- streaming responses in Gradio
"""

demo = gr.ChatInterface(
    fn=rag_chat,
    title="AIVerse Simple RAG Chat",
    description=description,
    examples=[
        "What is RAG and why is it useful?",
        "What are the two phases of a RAG system?",
        "Why should we use a virtual environment?",
        "How is OpenRouter used in this lab?",
    ],
)

if __name__ == "__main__":
    demo.queue().launch(
        server_name=os.getenv("GRADIO_SERVER_NAME") or None,
        server_port=int(os.getenv("GRADIO_SERVER_PORT", "7860")),
        share=os.getenv("GRADIO_SHARE", "false").lower() == "true",
    )
