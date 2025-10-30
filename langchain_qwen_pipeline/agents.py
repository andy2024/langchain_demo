# agents.py
# 代理：ReAct 代理，用于自动化决策

from langchain_ollama import ChatOllama
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from langchain_community.vectorstores import FAISS
from chains import create_retrieval_chain


def create_react_agent(vector_store: FAISS, model_name: str = "qwen2.5:1.5b"):
    """
    创建 ReAct 代理：定义任务流程和自动化决策。
    代理工具：检索向量存储或直接回答。
    """
    llm = ChatOllama(model=model_name, base_url="http://localhost:11434", temperature=0.3)

    # 定义工具
    retrieval_chain = create_retrieval_chain(vector_store, model_name)
    tools = [
        Tool(
            name="Retrieval Tool",
            func=lambda query: retrieval_chain({"query": query})["result"],
            description="使用此工具从向量存储中检索相关信息。"
        ),
        Tool(
            name="Direct Answer Tool",
            func=lambda query: llm.invoke(f"直接回答：{query}").content,
            description="使用此工具直接生成答案，而不检索。"
        )
    ]

    # 初始化代理
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.REACT_DESCRIPTION,
        verbose=True,
        handle_parsing_errors=True
    )
    return agent