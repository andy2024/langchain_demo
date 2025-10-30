from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 定义模型列表
models = ["gpt-oss:20b", "qwen2.5:1.5b", "deepseek-r1:1.5b"]

# 结构化提示词模板
prompt_template = """
你是一个专业的AI助手，任务是回答用户的问题。请严格遵循以下结构化要求：
1. 仅基于提供的上下文回答问题。
2. 如果无法回答，请明确说明“我不知道”。
3. 回答控制在6句话以内。

上下文: {context}
问题: {question}
回答:
"""

# 创建 PromptTemplate
prompt = PromptTemplate.from_template(prompt_template)

# 函数：调用指定模型并生成回答
def invoke_model(model_name, context, question):
    try:
        # 初始化 Ollama 模型
        llm = ChatOllama(
            model=model_name,
            base_url="http://localhost:11434",  # 默认 Ollama 本地服务地址
            temperature=0.3  # 设置温度，控制生成随机性
        )

        # 构建处理链
        chain = prompt | llm | StrOutputParser()

        # 调用模型
        response = chain.invoke({
            "context": context,
            "question": question
        })

        return response
    except Exception as e:
        return f"错误: {str(e)}"

# 测试用例
context = "LangChain 是一个用于构建 LLM 应用的框架，支持与外部数据源和工具集成。"
question = "LangChain 是什么？"

# 遍历模型并调用
for model in models:
    print(f"\n调用模型: {model}")
    response = invoke_model(model, context, question)
    print(f"回答: {response}")