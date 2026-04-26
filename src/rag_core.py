"""
Reusable RAG helpers for the AIVerse Simple RAG project.

This module keeps the Gradio app small. The implemented notebook also shows
the same ideas step by step so students can understand the full workflow.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


@dataclass
class Document:
    """A loaded source document."""

    source: str
    text: str


@dataclass
class Chunk:
    """A searchable piece of a source document."""

    source: str
    chunk_id: int
    text: str


@dataclass
class SearchResult:
    """One retrieved chunk with a similarity score."""

    source: str
    chunk_id: int
    score: float
    text: str


def read_pdf(path: Path) -> str:
    """Extract text from a PDF file."""
    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)


def load_documents(data_dir: str | os.PathLike[str]) -> List[Document]:
    """Load .txt, .md, and .pdf files from a folder."""
    root = Path(data_dir)
    if not root.exists():
        raise FileNotFoundError(f"Data folder not found: {root}")

    documents: List[Document] = []
    supported = {".txt", ".md", ".pdf"}

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in supported:
            continue

        if path.suffix.lower() == ".pdf":
            text = read_pdf(path)
        else:
            text = path.read_text(encoding="utf-8", errors="ignore")

        text = " ".join(text.split())
        if text:
            documents.append(Document(source=str(path.relative_to(root)), text=text))

    if not documents:
        raise ValueError(f"No supported documents found in {root}. Add .txt, .md, or .pdf files.")

    return documents


def chunk_text(text: str, chunk_size: int = 900, chunk_overlap: int = 150) -> List[str]:
    """Split text into overlapping character chunks.

    This simple chunker is intentionally easy for students to understand.
    Production systems often use token-aware or semantic chunking.
    """
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - chunk_overlap

    return chunks


def build_chunks(documents: Iterable[Document], chunk_size: int, chunk_overlap: int) -> List[Chunk]:
    """Create chunks for every document."""
    all_chunks: List[Chunk] = []

    for doc in documents:
        for idx, text in enumerate(chunk_text(doc.text, chunk_size, chunk_overlap), start=1):
            all_chunks.append(Chunk(source=doc.source, chunk_id=idx, text=text))

    return all_chunks


class SimpleRAGIndex:
    """A tiny in-memory vector index built with sentence-transformers + NumPy."""

    def __init__(self, chunks: List[Chunk], embedding_model: str):
        if not chunks:
            raise ValueError("Cannot build an index with zero chunks.")

        self.chunks = chunks
        self.model = SentenceTransformer(embedding_model)
        texts = [chunk.text for chunk in chunks]

        # Normalize embeddings so dot product is equivalent to cosine similarity.
        self.embeddings = self.model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
        self.embeddings = np.array(self.embeddings, dtype=np.float32)

    def search(self, query: str, top_k: int = 4) -> List[SearchResult]:
        """Return the most similar chunks for a query."""
        query_embedding = self.model.encode([query], normalize_embeddings=True)
        query_embedding = np.array(query_embedding[0], dtype=np.float32)

        scores = self.embeddings @ query_embedding
        top_k = min(top_k, len(self.chunks))
        top_indices = np.argsort(scores)[::-1][:top_k]

        return [
            SearchResult(
                source=self.chunks[i].source,
                chunk_id=self.chunks[i].chunk_id,
                score=float(scores[i]),
                text=self.chunks[i].text,
            )
            for i in top_indices
        ]


def format_context(results: List[SearchResult]) -> str:
    """Format retrieved chunks for insertion into the LLM prompt."""
    formatted = []
    for idx, result in enumerate(results, start=1):
        formatted.append(
            f"[{idx}] Source: {result.source} | Chunk: {result.chunk_id} | Score: {result.score:.3f}\n"
            f"{result.text}"
        )
    return "\n\n".join(formatted)


def format_sources(results: List[SearchResult]) -> str:
    """Format sources for display in the UI."""
    lines = []
    seen = set()
    for idx, result in enumerate(results, start=1):
        key = (result.source, result.chunk_id)
        if key in seen:
            continue
        seen.add(key)
        lines.append(f"[{idx}] {result.source} — chunk {result.chunk_id} — score {result.score:.3f}")
    return "\n".join(lines)
