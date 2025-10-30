from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

# 初始化模型，指定模型名称和 Ollama 默认地址
llm = ChatOllama(model="deepseek-r1:1.5b", base_url="http://localhost:11434", temperature=0.3)

# 定义提示词模板
template = """
你是一个智能助手，请根据以下问题回答：
问题: {question}
提供简洁且准确的回答。
"""

# 创建 PromptTemplate 实例
prompt = PromptTemplate.from_template(template)

# 格式化提示词，传入具体问题
question = "LangChain 和 DeepSeek-R1 有什么关系？"
formatted_prompt = prompt.format(question=question)

# 将格式化后的提示词传递给模型
response = llm.invoke(formatted_prompt)
print(response.content)