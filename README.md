# 🏦 Multilingual Banking FAQ Assistant (RAG)

An AI-powered assistant that retrieves information from a Banking FAQ PDF and provides answers in multiple languages using a **Retrieval-Augmented Generation (RAG)** pipeline.

---

## 📌 Problem Statement

Banks and financial institutions maintain large PDF documents for FAQs, policies, and product details. Customers often struggle to find answers quickly, and support teams get overloaded with repetitive queries. This assistant solves that by:

- Allowing anyone to **upload a banking FAQ PDF**
- **Asking questions in plain language**
- Getting **accurate, context-grounded answers** (not hallucinated)
- Receiving responses in **their preferred language**

---

## 🚀 Features

| Feature | Technology Used | Why This Choice |
|---|---|---|
| **PDF Ingestion** | PyMuPDF (fitz) | Fast, accurate text extraction from complex PDFs |
| **Text Chunking** | Custom sliding window | Preserves context across chunk boundaries using overlap |
| **Semantic Search** | Sentence-Transformers + FAISS | Efficient vector similarity search without a cloud database |
| **Answer Generation** | Google Gemini 1.5 Flash via LangChain | Cost-effective LLM with strong instruction-following |
| **Translation** | Google Gemini 1.5 Flash | Same LLM handles translation, reducing dependencies |
| **UI** | Streamlit | Rapid prototyping of data apps with minimal boilerplate |

---

## 🏗️ Architecture: Why RAG?

```
User Question
      │
      ▼
┌─────────────────┐
│  PDF Upload     │  ← PyMuPDF extracts raw text
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Text Chunking  │  ← Sliding window (200 words, 50 overlap)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FAISS Index    │  ← Sentence-Transformers embed chunks into vectors
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Semantic Search │  ← Top-3 most relevant chunks retrieved
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Gemini LLM     │  ← Answer generated ONLY from retrieved context
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Translation    │  ← Optional: Gemini translates to target language
└────────┬────────┘
         │
         ▼
      Answer
```

**RAG vs. Pure LLM:**
- A pure LLM may **hallucinate** banking facts it wasn't trained on
- RAG **grounds the answer** in your actual document — no fabrication
- Your PDF data stays **private** (not sent for training)

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.9 or higher
- A [Google AI Studio](https://aistudio.google.com/) account (free tier works)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/banking-faq-assistant.git
cd banking-faq-assistant
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r installation.txt
```

### Step 4: Configure API Key

1. Go to [Google AI Studio](https://aistudio.google.com/) → Get API Key
2. Open the `.env` file and replace the placeholder:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

### Step 5: Run the App

```bash
python3 -m streamlit run main.py
```

The app opens at `http://localhost:8501` in your browser.

---

## 📂 Project Structure

```
banking-faq-assistant/
├── main.py               # Streamlit UI — handles uploads, questions, display
├── .env                  # API keys (never commit this to GitHub!)
├── .gitignore            # Excludes .env and venv from version control
├── installation.txt      # Python dependencies
├── README.md             # This file
└── utils/
    ├── __init__.py       # Makes utils a Python package
    ├── file_loader.py    # PDF text extraction using PyMuPDF
    ├── embedder.py       # Chunking, FAISS indexing, and semantic search
    ├── qa_chain.py       # Answer generation using Gemini via LangChain
    └── translator.py     # Multilingual translation using Gemini
```

### Module Responsibilities

**`utils/file_loader.py`**
Extracts raw text from all pages of the uploaded PDF using PyMuPDF (`fitz`). Chosen over `pdfplumber` or `pypdf` for its speed and accuracy with complex layouts.

**`utils/embedder.py`**
- Splits text into overlapping chunks (200 words with 50-word overlap) to avoid cutting off mid-sentence context
- Uses `all-MiniLM-L6-v2` from Sentence-Transformers — a lightweight but powerful embedding model
- Stores vectors in a FAISS `IndexFlatL2` (exact L2 distance search) — no external vector DB needed
- At query time, embeds the question and retrieves the top-3 nearest chunks

**`utils/qa_chain.py`**
Constructs a prompt injecting the retrieved chunks as context, then calls Gemini 1.5 Flash to generate an answer strictly from that context. Uses `.invoke()` (LangChain's recommended method over direct `__call__`).

**`utils/translator.py`**
If the user selects a non-English language, sends the English answer to Gemini with a translation prompt. Reuses the same LLM to keep the stack simple.

---

## 🌍 Supported Languages

English · Hindi · French · Spanish · German · Arabic · Chinese · Japanese

---

## 🔒 Security Notes

- **Never commit your `.env` file** to GitHub. The `.gitignore` below protects you.
- Your PDF content is processed locally — only the question + retrieved chunks are sent to the Gemini API.

### Recommended `.gitignore`

```gitignore
.env
venv/
__pycache__/
*.pyc
.DS_Store
/tmp/
```

---

## 🧪 Testing the App

1. Find any banking FAQ PDF online (e.g., search "bank FAQ PDF filetype:pdf")
2. Upload it via the sidebar
3. Try questions like:
   - *"What are the charges for international transfers?"*
   - *"How do I reset my PIN?"*
   - *"What documents are needed to open an account?"*
4. Switch the language dropdown to Hindi or French and re-ask

---

## 🔧 Troubleshooting

| Issue | Fix |
|---|---|
| `GOOGLE_API_KEY not found` | Check your `.env` file is in the project root and has the correct key |
| `faiss` install fails | Try `pip install faiss-cpu --no-cache-dir` |
| `sentence_transformers` download slow | First run downloads the model (~90MB); subsequent runs use cache |
| Streamlit not found | Ensure your virtual environment is activated |

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

MIT License — free to use, modify, and distribute.
