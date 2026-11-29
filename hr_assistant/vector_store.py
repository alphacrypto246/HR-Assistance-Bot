from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embedding import get_embeddings_model
import os

# Build Vector Store
def build_vector_store(chunks):
    """Embed every chunk and build a searchable FAISS index in memory"""
    embeddings_model = get_embeddings_model()
    return FAISS.from_documents(chunks, embeddings_model)

# Save Vector Store
def save_vector_store(vector_store, path : str = config.VECTOR_STORE_PATH) -> None:
    """Save the FAISS index to disk so we don't have to rebuild it every time"""
    vector_store.save_local(path)

# Load Vector Store
def load_vector_store(path: str = config.VECTOR_STORE_PATH):
    """Load a previously saved FAISS index from disk"""
    embedding_model = get_embeddings_model()
    return FAISS.load_local(path, embedding_model, allow_dangerous_deserialization=True)

# Check Vector Store
def vector_store_exist(path: str = config.VECTOR_STORE_PATH) -> bool:
    """Check if vector store exists on the disk"""
    return os.path.exists(os.path.join(path, "index.faiss"))

# Vector Store Retriever
def get_retriever(vector_store, k: int = config.TOP_K_RESULT):
    """Turn a vector store into a retriever that returns the top-k matching chunks"""
    return vector_store.as_retriever(search_kwargs={"k":3})