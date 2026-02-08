# 🤖 AI Agent Demo

A custom AI agent with **RAG** (Retrieval-Augmented Generation), **conversation memory**, and **tool usage** — built with OpenAI and LangChain.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=flat-square&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F00?style=flat-square&logoColor=white)

---

## ✨ Features

- 🧠 **Conversational AI** — GPT-powered chat with context awareness
- 📄 **RAG** — Upload your documents, the AI answers from your knowledge base
- 💾 **Memory** — Remembers conversation history with automatic summarization
- 🔧 **Tools** — Extensible tool system (time, calculator, and more)
- 📝 **Source Citations** — Shows which documents the answer came from
- 🎨 **Rich CLI** — Beautiful terminal interface

## 🏗️ Architecture

```
User Question
     ↓
┌─────────────────┐
│  Knowledge Base  │ ← Documents (PDF, TXT, MD)
│  (ChromaDB)      │
└────────┬────────┘
         ↓ relevant context
┌─────────────────┐
│   AI Agent       │ ← System Prompt + Tools
│   (GPT-4o)       │ ← Conversation Memory
└────────┬────────┘
         ↓
   Accurate Answer
   + Source Citations
```

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/xesta44/ai-agent-demo.git
cd ai-agent-demo
pip install -r requirements.txt
```

### 2. Configure

```bash
cp .env.example .env
```

Edit `.env` with your OpenAI API key.

### 3. Add Documents

Drop your `.txt` or `.md` files into the `docs/` folder. An example FAQ is included.

### 4. Run

```bash
python main.py
```

The agent will automatically index your documents on first run.

## 📁 Project Structure

```
├── main.py           # CLI interface
├── agent.py          # Main agent (combines RAG + memory + tools)
├── rag.py            # Document loading, chunking, embedding, retrieval
├── memory.py         # Conversation memory with summarization
├── tools.py          # Extensible tool system
├── config.py         # Configuration
├── docs/             # Your documents go here
│   └── example-faq.txt
├── requirements.txt
└── .env.example
```

## 🔧 Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | — | Your OpenAI API key |
| `MODEL_NAME` | `gpt-4o-mini` | Chat model to use |
| `EMBEDDING_MODEL` | `text-embedding-3-small` | Embedding model for RAG |
| `CHUNK_SIZE` | `500` | Document chunk size (tokens) |
| `CHUNK_OVERLAP` | `50` | Overlap between chunks |

## 📄 License

MIT

---

**Need a custom AI agent for your business?** → [Hire me on Fiverr](https://www.fiverr.com/xestius)
