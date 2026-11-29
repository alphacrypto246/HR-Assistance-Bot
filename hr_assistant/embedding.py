from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config

def get_embeddings_model():
    """Return JINA embedding api"""
    return JinaEmbeddings(modal_name=config.EMBEDDING_MODEL_NAME)