# vector_store.py
# 向量存储：创建 FAISS 向量数据库并支持检索

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

def create_vector_store(docs: list[Document], embed_model: str = "nomic-embed-text") -> FAISS:
    """
    创建向量存储。
    """
    embeddings = OllamaEmbeddings(model=embed_model, base_url="http://localhost:11434")
    vector_store = FAISS.from_documents(docs, embeddings)
    return vector_store

def retrieve_documents(vector_store: FAISS, query: str, k: int = 3) -> list[Document]:
    """
    从向量存储中检索相关文档。
    """
    retriever = vector_store.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(query)