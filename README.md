# 🎓 RAG-Powered AI Teaching Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Llama3-black?style=for-the-badge&logo=ollama&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20DB-FF6B35?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**An intelligent, fully local AI Teaching Assistant that transforms educational videos into a searchable knowledge base — powered by RAG, Llama3, and ChromaDB.**

[Features](#-features) • [How It Works](#-how-it-works) • [Installation](#-installation) • [Usage](#-usage) • [Project Structure](#-project-structure) • [Tech Stack](#-tech-stack) • [Contributing](#-contributing)

</div>

---

## 📌 Overview

Traditional video-based learning forces students to scrub through hours of content to find answers. **RAG-Powered AI Teaching Assistant** solves this by converting course videos into a semantic knowledge base that students can query in natural language — getting precise, context-aware answers with source timestamps.

> Ask a question. Get an answer. Know exactly *where* in the video it came from.

This project runs **100% locally** — no cloud APIs, no data leaving your machine.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎬 **Video-to-Knowledge Pipeline** | Automatically extracts and processes audio from educational videos |
| 🔊 **Speech-to-Text Transcription** | Converts spoken content into searchable text with timestamps |
| 🧩 **Intelligent Text Chunking** | Splits transcripts into semantically meaningful segments |
| 🔢 **Vector Embeddings** | Generates dense embeddings for semantic similarity search |
| 🗄️ **ChromaDB Integration** | Persists and retrieves vectors efficiently at scale |
| 🤖 **Llama3 via Ollama** | Generates context-aware, natural language answers locally |
| ⏱️ **Timestamp-Based Retrieval** | Points users to the exact moment in the video |
| 🔒 **Fully Local & Private** | Zero external API calls — your data stays on your machine |
| 🧱 **Modular Architecture** | Clean, extensible Python modules for each pipeline stage |

---

## 🧠 How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                    RAG Pipeline Overview                      │
└─────────────────────────────────────────────────────────────┘

  📹 Video File
       │
       ▼
  🔊 Audio Extraction          (FFmpeg / MoviePy)
       │
       ▼
  📝 Speech-to-Text            (Whisper / SpeechRecognition)
       │
       ▼
  ✂️  Text Chunking             (Sliding window with overlap)
       │
       ▼
  🔢 Embedding Generation      (Sentence Transformers)
       │
       ▼
  🗄️  Store in ChromaDB         (Persistent vector store)
       │
       ▼
  ❓ User Query
       │
       ▼
  🔍 Semantic Search            (Cosine similarity retrieval)
       │
       ▼
  🤖 Llama3 Answer Generation   (via Ollama)
       │
       ▼
  💬 Context-Aware Answer + Timestamps
```

---

## 🛠️ Installation

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or higher
- [Ollama](https://ollama.ai) — for running Llama3 locally
- [FFmpeg](https://ffmpeg.org/download.html) — for audio extraction

### Step 1 — Clone the Repository

```bash
git clone https://github.com/dibyajyotihui277-cell/RAG-Powered-AI-Teaching-Assistant.git
cd RAG-Powered-AI-Teaching-Assistant
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Pull the Llama3 Model

```bash
ollama pull llama3
```

### Step 5 — Verify Ollama is Running

```bash
ollama serve
```

---

## 🚀 Usage

### 1. Ingest a Video

Place your educational video in the `data/videos/` folder, then run:

```bash
python ingest.py --video data/videos/your_lecture.mp4
```

This will transcribe the video, chunk the text, generate embeddings, and store everything in ChromaDB.

### 2. Ask Questions

```bash
python query.py --question "What is the difference between supervised and unsupervised learning?"
```

**Example Output:**
```
Answer:
  Supervised learning uses labeled data where the model learns from input-output
  pairs. Unsupervised learning finds hidden patterns in unlabeled data...

Source:
  📍 Timestamp: 00:12:34  →  your_lecture.mp4
```

---

## 📁 Project Structure

```
RAG-Powered-AI-Teaching-Assistant/
│
├── data/
│   └── videos/              # Place your input videos here
│
├── chroma_db/               # Persisted ChromaDB vector store
│
├── src/
│   ├── audio_extractor.py   # Extracts audio from video files
│   ├── transcriber.py       # Speech-to-text conversion
│   ├── chunker.py           # Text chunking with overlap
│   ├── embedder.py          # Embedding generation
│   ├── vector_store.py      # ChromaDB read/write operations
│   └── rag_pipeline.py      # End-to-end RAG query pipeline
│
├── ingest.py                # Entry point: video → ChromaDB
├── query.py                 # Entry point: question → answer
├── requirements.txt
└── README.md
```

---

## 🧰 Tech Stack

| Component | Technology |
|---|---|
| **Language Model** | [Llama3](https://ollama.ai/library/llama3) via [Ollama](https://ollama.ai) |
| **Vector Database** | [ChromaDB](https://www.trychroma.com/) |
| **Embeddings** | [Sentence Transformers](https://www.sbert.net/) |
| **Speech-to-Text** | [OpenAI Whisper](https://github.com/openai/whisper) |
| **Audio Processing** | [FFmpeg](https://ffmpeg.org/) / [MoviePy](https://zulko.github.io/moviepy/) |
| **Language** | Python 3.10+ |

---

## 🗺️ Roadmap

- [ ] Web UI with Streamlit or Gradio
- [ ] Multi-video course ingestion
- [ ] PDF and slide deck support
- [ ] Quiz generation from video content
- [ ] Docker containerization
- [ ] REST API endpoint

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add: your feature description"`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please open an issue first to discuss major changes.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Dibyajyoti**
- GitHub: [@dibyajyotihui277-cell](https://github.com/dibyajyotihui277-cell)

---

<div align="center">

⭐ If this project helped you, please consider giving it a star!

</div>
