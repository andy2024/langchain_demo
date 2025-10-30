# rag_vector_store.py
# 此脚本演示如何使用 LangChain 和 FAISS 创建向量存储，并结合 RAG 回答问题。
# 要求：pip install langchain langchain-community langchain-ollama faiss-cpu

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

# 示例 Markdown 文档内容
SAMPLE_MD_CONTENT = """
# 示例文档

## 引言
这是一个用于测试 LangChain RAG 管道的示例文档。

## 数据采集工具
- Python Requests：用于从 API 或网页获取数据。
- MySQL Connector：用于连接数据库。
- LangChain DocumentLoaders：用于加载文件（如 Markdown、PDF、Word）。

## 结论
此文档用于展示向量存储在 RAG 中的作用。
"""


# 创建示例 Markdown 文件
def create_sample_md(file_path="sample_rag.md"):
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(SAMPLE_MD_CONTENT)
    return file_path


# 加载文档
def load_documents(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件 {file_path} 不存在")
    loader = TextLoader(file_path, encoding="utf-8")
    return loader.load()


# 预处理文档（分块）
def preprocess_documents(documents, chunk_size=500, chunk_overlap=50):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return text_splitter.split_documents(documents)


# 创建向量存储
def create_vector_store(documents, embed_model="nomic-embed-text"):
    embeddings = OllamaEmbeddings(model=embed_model, base_url="http://localhost:11434")
    vector_store = FAISS.from_documents(documents, embeddings)
    return vector_store


# RAG 管道：检索并生成回答
def rag_pipeline(question, vector_store, model_name="qwen2.5:1.5b"):
    llm = ChatOllama(model=model_name, base_url="http://localhost:11434", temperature=0.3)

    # 提示词模板
    prompt_template = """
    你是一个专业的 AI 助手，根据提供的上下文回答问题。
    上下文: {context}
    问题: {question}
    回答：
    """
    prompt = PromptTemplate.from_template(prompt_template)

    # 检索相关文档
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    relevant_docs = retriever.invoke(question)
    context = "\n".join([doc.page_content for doc in relevant_docs])

    # 构建 RAG 链
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"context": context, "question": question})

    return {
        "answer": response,
        "retrieved_context": context
    }


# 主函数
def main():
    # 创建示例 Markdown 文件
    file_path = create_sample_md()

    # 1. 加载文档
    print("正在加载文档...")
    documents = load_documents(file_path)

    # 2. 预处理文档
    print("正在预处理文档...")
    chunks = preprocess_documents(documents)

    # 3. 创建向量存储
    print("正在创建向量存储...")
    vector_store = create_vector_store(chunks)

    # 4. 测试 RAG 管道
    question = "数据采集支持哪些工具？"
    print(f"\n问题: {question}")
    response = rag_pipeline(question, vector_store)

    print("\nRAG 输出:")
    print(f"回答: {response['answer']}")
    print(f"\n检索到的上下文:\n{response['retrieved_context']}")


if __name__ == "__main__":
    main()