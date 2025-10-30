from langchain_ollama import ChatOllama

# 初始化模型，指定模型名称和 Ollama 默认地址[](http://localhost:11434)
llm = ChatOllama(model="deepseek-r1:1.5b", base_url="http://localhost:11434", temperature=0.3)

# 测试模型响应
response = llm.invoke("你好，请介绍一下自己。")
print(response.content)