# RAG Basics

Retrieval-Augmented Generation, usually called RAG, is a pattern for connecting a large language model to external knowledge.

A standard RAG system has two major phases.

## Offline indexing phase

The offline phase prepares the knowledge base before users ask questions. Documents are loaded from sources such as Markdown files, PDFs, web pages, internal documentation, or cloud storage. The documents are split into chunks because LLMs and embedding models work better with smaller pieces of focused text. Each chunk is converted into a vector embedding. The embeddings and chunk metadata are stored in an index or vector database.

## Online query phase

The online phase runs when a user asks a question. The question is embedded into the same vector space as the document chunks. The system searches for chunks that are semantically similar to the question. The retrieved chunks are inserted into the prompt as context. The LLM then generates an answer using the question and the retrieved context.

## Why RAG is useful

RAG reduces hallucination by grounding responses in trusted documents. It also allows an application to use private or recent information that may not be present in the LLM's training data. RAG is often better than fine-tuning when the main requirement is factual lookup from a changing knowledge base.

## Common quality levers

The most important quality levers in basic RAG are document quality, chunk size, chunk overlap, embedding model choice, number of retrieved chunks, prompt quality, and evaluation questions. Small improvements in chunking and retrieval can significantly improve answer quality.
