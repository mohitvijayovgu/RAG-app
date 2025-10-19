from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import (
    UnstructuredHTMLLoader,
    UnstructuredWordDocumentLoader,
    PyPDFLoader
)
from typing import List
from langchain_core.documents import Document
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize global variables
_client = None
_vectorstore = None

# Verify API key is loaded
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# Text splitter configuration
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

def get_vectorstore():
    """Get or create the vectorstore instance"""
    global _client, _vectorstore
    if _vectorstore is None:
        _client = QdrantClient(path="./qdrant_db")
        embeddings = OpenAIEmbeddings()
        
        # Check if collection exists, if not create it
        collections = _client.get_collections().collections
        if not any(c.name == "documents" for c in collections):
            _client.create_collection(
                collection_name="documents",
                vectors_config=models.VectorParams(
                    size=1536,  # OpenAI embeddings dimension
                    distance=models.Distance.COSINE
                )
            )
        
        _vectorstore = QdrantVectorStore(
            client=_client,
            collection_name="documents",
            embedding=embeddings
        )
    return _vectorstore

def load_document_and_split(file_path: str) -> List[Document]:
    """Load and split document into chunks"""
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith(".docx"):
        loader = UnstructuredWordDocumentLoader(file_path)
    elif file_path.endswith(".html"):
        loader = UnstructuredHTMLLoader(file_path)
    else:
        raise ValueError("Unsupported file type. Only .pdf, .docx, and .html are supported.")
    documents = loader.load()
    return text_splitter.split_documents(documents)

def index_document_to_qdrant(file_path: str, file_id: int) -> bool:
    try:
        print(f"Loading and splitting document: {file_path}")
        splits = load_document_and_split(file_path)
        print(f"Created {len(splits)} splits")

        for split in splits:
            split.metadata["file_id"] = file_id

        print(f"Adding documents to vectorstore...")
        vectorstore = get_vectorstore()
        vectorstore.add_documents(splits)
        print(f"Successfully indexed document with file_id: {file_id}")
        
        return True
    except Exception as e:
        print(f"Error indexing document: {e}")
        import traceback
        traceback.print_exc()
        return False

def delete_document_from_qdrant(file_id: int) -> bool:
    try:
        vectorstore = get_vectorstore()
        filter_criteria = {"filter": {"must": [{"key": "file_id", "match": {"value": file_id}}]}}
        _client.delete(
            collection_name="documents",
            **filter_criteria
        )
        print(f"Deleted documents for file_id {file_id}")
        return True
    except Exception as e:
        print(f"Error deleting documents: {e}")
        return False