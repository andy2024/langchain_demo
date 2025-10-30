# main.py
# 主脚本：集成所有组件并测试

import os
from data_pipeline import load_documents, preprocess_documents
from vector_store import create_vector_store, retrieve_documents
from chains import create_llm_chain, create_retrieval_chain
from agents import create_react_agent


def create_sample_files():
    """
    创建示例 Markdown 和 Word 文件以供测试。
    """
    sample_md_content = """
# 示例 Markdown 文档

## 引言
这是一个用于测试 LangChain 数据管道的示例 Markdown 文件。

## 关键特性
- 使用 LangChain 加载数据。
- 支持向量存储和 RAG。

## 结论
此文档演示了 LLM 应用。
"""
    sample_docx_content = """
示例 Word 文档

引言
这是一个用于测试 LangChain 数据管道的示例 Word 文档。

关键特性
- 使用 LangChain 加载数据。
- 支持向量存储和 RAG。

结论
此文档演示了 LLM 应用。
"""
    os.makedirs("sample_data", exist_ok=True)

    # 创建 sample.md
    with open("sample_data/sample.md", "w", encoding="utf-8") as f:
        f.write(sample_md_content)

    # 创建 sample.docx（简单的文本模拟，实际 DOCX 需要 python-docx）
    with open("sample_data/sample.docx", "w", encoding="utf-8") as f:
        f.write(sample_docx_content)


def test_pipeline():
    # 确保 sample_data 文件夹和文件存在
    create_sample_files()

    # 1. 数据管道测试
    file_paths = ["sample_data/sample.md", "sample_data/sample.docx"]
    try:
        docs = load_documents(file_paths)
        chunks = preprocess_documents(docs)
        print(f"数据管道测试：加载 {len(docs)} 个文档，分块成 {len(chunks)} 个。")
    except Exception as e:
        print(f"数据管道测试失败: {str(e)}")
        return

    # 2. 向量存储测试
    try:
        vector_store = create_vector_store(chunks)
        query = "LangChain 的关键特性是什么？"
        retrieved = retrieve_documents(vector_store, query)
        print(f"向量存储测试：检索到 {len(retrieved)} 个相关文档。")
    except Exception as e:
        print(f"向量存储测试失败: {str(e)}")
        return

    # 3. 链测试
    try:
        llm_chain = create_llm_chain()
        llm_response = llm_chain({"question": query})["text"]
        print(f"LLMChain 测试：{llm_response[:100]}...")
    except Exception as e:
        print(f"LLMChain 测试失败: {str(e)}")
        return

    try:
        retrieval_chain = create_retrieval_chain(vector_store)
        rag_response = retrieval_chain({"query": query})["result"]
        print(f"RetrievalQA 测试：{rag_response[:100]}...")
    except Exception as e:
        print(f"RetrievalQA 测试失败: {str(e)}")
        return

    # 4. 代理测试
    try:
        agent = create_react_agent(vector_store)
        agent_response = agent({"input": query})["output"]
        print(f"ReAct 代理测试：{agent_response[:100]}...")
    except Exception as e:
        print(f"ReAct 代理测试失败: {str(e)}")


if __name__ == "__main__":
    test_pipeline()