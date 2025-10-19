# 🤖 RAG Chatbot - Intelligent Document Q&A System

An AI-powered Retrieval-Augmented Generation (RAG) chatbot that enables intelligent conversations based on your uploaded documents. Built with LangChain, OpenAI GPT models, and modern Python frameworks.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This RAG chatbot application combines the power of Large Language Models with retrieval-based systems to provide accurate, context-aware responses based on your specific documents. Unlike traditional chatbots limited by their training data, this system retrieves relevant information from your uploaded documents in real-time and generates intelligent responses.

### Use Cases

- 📚 **Document Analysis**: Ask questions about lengthy PDFs, research papers, or reports
- 📖 **Knowledge Management**: Create a conversational interface for your documentation
- 🎓 **Educational Assistant**: Interactive learning from course materials
- 💼 **Business Intelligence**: Query internal documents and manuals

## ✨ Features

### Core Functionality
- 🔍 **Semantic Search**: Vector-based document retrieval using Qdrant
- 💬 **Conversational AI**: Context-aware responses with chat history
- 📄 **Multi-Format Support**: PDF, DOCX, TXT, and HTML files
- 🔄 **Session Management**: Persistent conversation tracking
- 🎛️ **Multi-Model Support**: Choose between GPT-4o and GPT-4o-mini

### Document Management
- ⬆️ **Upload Documents**: Easy document ingestion and processing
- 📋 **List Documents**: View all uploaded documents with metadata
- 🗑️ **Delete Documents**: Remove documents from both database and vector store
- 🔐 **Secure Storage**: SQLite for metadata, Qdrant for vectors

### User Interface
- 🎨 **Interactive UI**: Clean Streamlit frontend
- 📊 **Response Details**: View model used, session ID, and generated answers
- 🔄 **Real-time Updates**: Instant document list refresh
- 📱 **Responsive Design**: Works on desktop and tablet devices

## 🏗️ Architecture

```
┌─────────────┐
│  Streamlit  │  Frontend UI
│   Frontend  │
└──────┬──────┘
       │ HTTP Requests
       ▼
┌─────────────┐
│   FastAPI   │  REST API Layer
│   Backend   │
└──────┬──────┘
       │
       ├─────────┐
       ▼         ▼
┌──────────┐ ┌──────────┐
│ SQLite   │ │  Qdrant  │  Storage Layer
│ Database │ │  Vector  │
└──────────┘ └──────────┘
       │         │
       └────┬────┘
            ▼
    ┌───────────────┐
    │   LangChain   │  AI Orchestration
    │  + OpenAI API │
    └───────────────┘
```

### Data Flow

1. **Document Upload** → File Processing → Text Extraction → Chunking → Embedding Generation → Vector Storage
2. **Query Processing** → Semantic Search → Context Retrieval → LLM Processing → Response Generation
3. **Session Management** → Chat History Storage → Context Maintenance → Continuous Conversation

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **LangChain**: Framework for developing LLM applications
- **OpenAI API**: GPT-4o and GPT-4o-mini models
- **SQLite**: Lightweight database for metadata storage

### AI/ML
- **Qdrant**: Vector database for semantic search
- **HuggingFace**: Embedding models for document vectorization
- **LangChain Components**:
  - Document Loaders (PDF, DOCX, Text, HTML)
  - Text Splitters (Recursive Character Text Splitter)
  - Vector Stores (Qdrant)
  - Chat Models (OpenAI)

### Frontend
- **Streamlit**: Interactive web application framework
- **Requests**: HTTP library for API communication

### DevOps
- **Git**: Version control
- **Python Virtual Environment**: Dependency isolation

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- OpenAI API Key
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Adarshpandey2003/rag_app.git
cd rag_app
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 5: Install Required Models

```bash
# The application will automatically download required models on first run
```

## 🚀 Usage

### Starting the Backend (FastAPI)

```bash
# From the root directory
python -m uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Starting the Frontend (Streamlit)

```bash
# Open a new terminal, activate venv
cd streamlit
streamlit run streamlit_main.py
```

The UI will open automatically at `http://localhost:8501` or `http://localhost:8502`

### Using the Application

1. **Upload Documents**:
   - Select a file (PDF, DOCX, TXT, HTML)
   - Click "Upload" button
   - Wait for processing confirmation

2. **Ask Questions**:
   - Type your question in the chat input
   - Select your preferred model (GPT-4o or GPT-4o-mini)
   - View the AI-generated response

3. **Manage Documents**:
   - Click "Refresh Document List" to see all documents
   - Select a document and click "Delete" to remove it

## 📡 API Endpoints

### Chat Endpoint
```http
POST /chat
Content-Type: application/json

{
  "query": "What is this document about?",
  "session_id": "optional-session-id",
  "model": "gpt-4o-mini"
}
```

### Upload Document
```http
POST /upload-doc
Content-Type: multipart/form-data

file: <binary-file-data>
```

### List Documents
```http
GET /list-doc
```

### Delete Document
```http
DELETE /delete-doc
Content-Type: application/json

{
  "file_id": 1
}
```

### Health Check
```http
GET /
```

## 📁 Project Structure

```
rag_app/
│
├── main.py                 # FastAPI application
├── langchain_utils.py      # LangChain RAG chain setup
├── db_utils.py            # Database operations
├── qdrant.py              # Vector database operations
├── pydantic_model.py      # Data models
├── test_upload.py         # Testing utilities
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (not in repo)
├── .gitignore            # Git ignore rules
│
├── streamlit/            # Frontend application
│   ├── streamlit_main.py  # Main Streamlit app
│   ├── sidebar.py         # Sidebar component
│   ├── chat_interface.py  # Chat UI component
│   └── api_utils.py       # API communication utilities
│
├── qdrant_db/            # Vector database storage (gitignored)
└── rag_app.db            # SQLite database (gitignored)
```

## ⚙️ Configuration

### Model Selection

Edit `langchain_utils.py` to change default models:

```python
# Available models
MODEL_GPT4O = "gpt-4o"
MODEL_GPT4O_MINI = "gpt-4o-mini"
```

### Chunking Parameters

Adjust text splitting in `langchain_utils.py`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Adjust chunk size
    chunk_overlap=200     # Adjust overlap
)
```

### Vector Database

Configure Qdrant settings in `qdrant.py`:

```python
client = QdrantClient(path="./qdrant_db")
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Add docstrings to functions
- Write unit tests for new features
- Update README for significant changes

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://python.langchain.com/) for the amazing framework
- [OpenAI](https://openai.com/) for powerful language models
- [Qdrant](https://qdrant.tech/) for efficient vector search
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent web framework
- [Streamlit](https://streamlit.io/) for making UI development simple

## 📧 Contact

**Adarsh Pandey**

- GitHub: [@Adarshpandey2003](https://github.com/Adarshpandey2003)
- LinkedIn: [Connect with me](https://linkedin.com/in/your-profile)
- Email: adarshpandey.200304@gmail.com

## 🗺️ Roadmap

- [ ] Add support for more document formats (CSV, Excel, PowerPoint)
- [ ] Implement user authentication and authorization
- [ ] Add document summarization feature
- [ ] Support for multiple vector databases
- [ ] Implement caching for faster responses
- [ ] Add monitoring and analytics dashboard
- [ ] Docker containerization
- [ ] Deploy to cloud platform (AWS/Azure/GCP)

---

⭐ If you find this project useful, please consider giving it a star!

**Made with ❤️ by Adarsh Pandey**
