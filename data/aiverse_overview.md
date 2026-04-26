# AIVerse Simple RAG Knowledge Base

AIVerse.school teaches practical AI skills through hands-on workshops, corporate training, and developer-focused labs.

The goal of this sample RAG project is to help students understand how retrieval-augmented generation works end to end:
1. Load documents.
2. Split documents into smaller chunks.
3. Convert chunks into embeddings.
4. Retrieve the most relevant chunks for a user question.
5. Ask an LLM to answer using only the retrieved context.

A good RAG answer should be grounded in the provided context, include citations, and avoid making up information.

For classroom use, this project intentionally uses local embeddings and a lightweight document folder. This keeps the architecture simple and lets students focus on the core RAG workflow before moving to production systems like AWS Bedrock Knowledge Bases, OpenSearch, Pinecone, or pgvector.
