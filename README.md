# 🤖 AI PDF Question Answering Bot

A simple AI-powered PDF question answering system using GroqCloud LLMs, FAISS vector search, and Streamlit.

## 🌟 Features

- **PDF Text Extraction**: Extract text from PDF documents using PyMuPDF
- **Intelligent Chunking**: Split documents into overlapping chunks
- **Semantic Embeddings**: Generate embeddings using Sentence Transformers
- **Vector Search**: Fast similarity search using FAISS
- **AI-Powered Answers**: Generate answers using GroqCloud LLMs
- **Web Interface**: Clean Streamlit interface

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- GroqCloud API key ([Get one here](https://console.groq.com/))

### Installation

1. **Install dependencies**
```bash
pip install -r requirements.txt
```

2. **Set up environment variables**
```bash
# Create .env file and add your API key
GROQ_API_KEY=your_groq_api_key_here
```

3. **Run the application**
```bash
streamlit run streamlit_app.py
```

## 📋 Project Structure

```
AI QNA BOT/
├── src/                          # Core modules
│   ├── pdf_processor.py         # PDF text extraction
│   ├── text_chunker.py          # Text chunking
│   ├── embedding_generator.py   # Embeddings
│   ├── vector_store.py          # FAISS operations
│   └── groq_llm.py             # GroqCloud interface
├── utils/                        # Helper utilities
│   └── helpers.py               # File handling
├── data/                         # PDF storage
├── main.py                       # Core pipeline
├── streamlit_app.py             # Web interface
└── requirements.txt             # Dependencies
```

## 🖥️ Usage

1. **Start the application**: `streamlit run streamlit_app.py`
2. **Upload PDF**: Use the file uploader
3. **Process PDF**: Click "Process PDF"
4. **Ask Questions**: Type questions and get AI answers

## 💡 Example Questions

- "What is the main topic of this document?"
- "Can you summarize the key findings?"
- "Who are the authors?"
- "What are the main conclusions?"

## 🔧 Configuration

### Environment Variables
```env
GROQ_API_KEY=your_groq_api_key_here
```

### Available Models
- `llama3-70b-8192` (default)
- `llama3-8b-8192`
- `mixtral-8x7b-32768`

## 🔍 Troubleshooting

1. **GROQ_API_KEY not found**: Create `.env` file with your API key
2. **PDF extraction fails**: Ensure PDF is not password protected
3. **Memory errors**: Use smaller PDF files or reduce chunk size

## 📄 License

MIT License

---

**Built with GroqCloud LLMs and Streamlit**