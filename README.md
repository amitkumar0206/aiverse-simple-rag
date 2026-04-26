# AIVerse Simple RAG Project

A beginner-friendly project for teaching how to build a simple Retrieval-Augmented Generation (RAG) agent using Jupyter notebooks, local embeddings, OpenRouter, and a Gradio chat UI.

Built for: **AIVerse.school**  
Class topic: **Build a Simple RAG Agent**

---

## What this project includes

```text
aiverse-simple-rag/
├── README.md
├── requirements.txt
├── requirement.txt
├── .env.example
├── .gitignore
├── app.py
├── src/
│   └── rag_core.py
├── data/
│   └── sample_docs/
│       ├── aiverse_overview.md
│       ├── rag_basics.md
│       ├── python_setup.md
│       └── openrouter_notes.md
└── notebooks/
    ├── 01_simple_rag_complete.ipynb
    └── 02_simple_rag_student.ipynb
```

### Files

| File | Purpose |
|---|---|
| `requirements.txt` | Python dependencies for the project |
| `requirement.txt` | Duplicate dependency file because some students may type the singular name |
| `.env.example` | Template for storing the OpenRouter API key |
| `README.md` | Setup and run instructions |
| `notebooks/01_simple_rag_complete.ipynb` | Fully implemented notebook for instructor demo |
| `notebooks/02_simple_rag_student.ipynb` | Student version with TODO sections |
| `app.py` | Gradio chat UI with streaming responses |
| `src/rag_core.py` | Reusable RAG helper functions |
| `data/sample_docs/` | Small sample knowledge base |

---

## Architecture

This project uses a simple local RAG architecture.

```text
Documents
   ↓
Load text
   ↓
Split into chunks
   ↓
Create local embeddings with sentence-transformers
   ↓
Store embeddings in a small in-memory NumPy index
   ↓
User asks a question
   ↓
Retrieve most relevant chunks
   ↓
Send question + retrieved context to OpenRouter
   ↓
Stream final answer in notebook or Gradio UI
```

This is intentionally simple for teaching. In production, the same design can be upgraded with a managed vector database, authentication, monitoring, evaluation, and cloud deployment.

---

## Prerequisites

Install these before starting:

1. Python 3.10 or later
2. VS Code or another code editor
3. Jupyter Notebook support
4. OpenRouter account and API key
5. Internet connection for:
   - installing packages
   - downloading the local embedding model on first run
   - calling the OpenRouter API

---

## 1. Create the project environment

Open a terminal in the project folder.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Then activate again:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## 2. Register the virtual environment as a Jupyter kernel

Run this after installing dependencies.

```bash
python -m ipykernel install --user --name aiverse-rag --display-name "Python (AIVerse RAG)"
```

When opening the notebooks, select the kernel:

```text
Python (AIVerse RAG)
```

---

## 3. Set up the OpenRouter API key

1. Go to OpenRouter.
2. Create or sign in to your account.
3. Go to the API Keys section.
4. Create a new key.
5. Copy the key.
6. In this project, copy `.env.example` to `.env`.

### macOS / Linux

```bash
cp .env.example .env
```

### Windows PowerShell

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace this:

```text
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

with your actual key:

```text
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxx
```

Do not commit `.env` to GitHub.

OpenRouter uses an OpenAI-compatible API style, so this project uses the OpenAI Python SDK with:

```python
base_url="https://openrouter.ai/api/v1"
```

You can change the model in `.env`:

```text
OPENROUTER_MODEL=openai/gpt-4o-mini
```

---

## 4. Run the completed notebook

Start Jupyter:

```bash
jupyter notebook
```

Open:

```text
notebooks/01_simple_rag_complete.ipynb
```

Run the notebook from top to bottom.

You will learn:

1. How to import libraries
2. How to load environment variables
3. How to load documents
4. How to chunk documents
5. How to create embeddings
6. How to retrieve relevant chunks
7. How to build a RAG prompt
8. How to call OpenRouter
9. How to produce a final grounded answer with citations

---

## 5. Use the student notebook

Open:

```text
notebooks/02_simple_rag_student.ipynb
```

This version contains TODOs for students to implement:

1. load documents
2. chunk text
3. create embeddings
4. retrieve relevant chunks
5. build the RAG prompt
6. call the LLM
7. test the final RAG agent

Recommended teaching flow:

1. First, demo the complete notebook.
2. Then ask students to complete the student notebook.
3. Finally, compare their implementation with the complete version.

---

## 6. Run the Gradio chat UI

Make sure your virtual environment is active and `.env` is configured.

```bash
python app.py
```

Open the local URL printed in the terminal. It usually looks like:

```text
http://127.0.0.1:7860
```

Ask questions such as:

```text
What is RAG and why is it useful?
```

```text
What are the two phases of RAG?
```

```text
Why should we use a virtual environment?
```

The app streams the response and shows retrieved sources at the end.

---

## 7. Add your own documents

Add `.txt`, `.md`, or `.pdf` files to:

```text
data/sample_docs/
```

Then restart the notebook kernel or restart `app.py`.

For a class exercise, ask students to add their own company policy, course content, or documentation file and test how the RAG output changes.

---

## 8. Common troubleshooting

### `OPENROUTER_API_KEY is missing`

You did not create `.env`, or the key name is incorrect.

Check that `.env` contains:

```text
OPENROUTER_API_KEY=your-key
```

### `ModuleNotFoundError`

The virtual environment is not active, or dependencies were not installed.

Run:

```bash
pip install -r requirements.txt
```

### Jupyter is using the wrong Python

Install and select the kernel:

```bash
python -m ipykernel install --user --name aiverse-rag --display-name "Python (AIVerse RAG)"
```

Then select `Python (AIVerse RAG)` inside Jupyter.

### First run is slow

The embedding model downloads the first time it is used. After that, it is cached locally.

### Poor answers

Try:

1. adding better source documents
2. reducing chunk size
3. increasing chunk overlap
4. increasing `RAG_TOP_K`
5. improving the prompt
6. asking more specific questions

---

## Teaching notes

Suggested 90-minute class flow:

| Time | Activity |
|---:|---|
| 0-10 min | Explain RAG concept and architecture |
| 10-25 min | Set up venv, dependencies, and `.env` |
| 25-50 min | Walk through complete notebook |
| 50-75 min | Students complete TODO notebook |
| 75-90 min | Run Gradio UI and test questions |

Suggested 2-hour class flow:

| Time | Activity |
|---:|---|
| 0-15 min | RAG concept and use cases |
| 15-30 min | Environment setup |
| 30-65 min | Instructor notebook walkthrough |
| 65-95 min | Student implementation |
| 95-115 min | Gradio streaming UI demo |
| 115-120 min | Recap and next steps |

---

## Next improvements

After students understand this simple version, extend it with:

1. FAISS, Chroma, Pinecone, OpenSearch, or pgvector
2. PDF upload from the UI
3. source previews and clickable citations
4. conversation memory
5. reranking
6. evaluation questions
7. LangSmith tracing
8. AWS deployment with Lambda, API Gateway, S3, and Bedrock

---

## License

For AIVerse.school classroom use.
