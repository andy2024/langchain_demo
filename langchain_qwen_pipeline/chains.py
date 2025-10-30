# chains.py
# 链：LLMChain 和 RetrievalQA

from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chains import LLMChain
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS

def create_llm_chain(model_name: str = "qwen2.5:1.5b") -> LLMChain:
    """
    创建简单 LLMChain，用于直接生成。
    """
    llm = ChatOllama(model=model_name, base_url="http://localhost:11434", temperature=0.3)
    prompt = PromptTemplate.from_template("回答以下问题：{question}\n回答：")
    return LLMChain(llm=llm, prompt=prompt)

def create_retrieval_chain(vector_store: FAISS, model_name: str = "qwen2.5:1.5b") -> RetrievalQA:
    """
    创建 RetrievalQA 链，用于 RAG。
    """
    llm = ChatOllama(model=model_name, base_url="http://localhost:11434", temperature=0.3)
    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(search_kwargs={"k": 3})
    )