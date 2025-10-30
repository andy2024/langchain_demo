from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
import os
import httpx
import asyncio
import nest_asyncio

# 示例用法
nest_asyncio.apply()

# DeepSeek API 配置
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "sk-e123123392b8e4722b5783861a8b222323")

# 方法 1: 根据用户选择的模型初始化
def initialize_model(model_name: str, api_key: str = None) -> object:
    """
    根据用户选择的模型初始化语言模型。
    参数:
        model_name (str): 模型名称，例如 "deepseek-r1:1.5b" 或 "gpt-4o-mini"
        api_key (str, optional): 云端 API 密钥
    返回:
        模型实例
    """
    if model_name == "deepseek-r1:1.5b":
        return ChatOllama(model=model_name, base_url="http://localhost:11434", temperature=0.3)
    elif model_name == "gpt-4o-mini":
        if not api_key:
            raise ValueError("OpenAI API 密钥缺失")
        return ChatOpenAI(model=model_name, api_key=api_key, temperature=0.3)
    elif model_name == "deepseek-chat":
        if not api_key:
            raise ValueError("DeepSeek API 密钥缺失或无效")
        # 这里暂时使用 ChatOpenAI 占位，实际应实现 DeepSeek API 调用
        return ChatOpenAI(model=model_name, api_key=api_key, temperature=0.3)  # 需替换为 DeepSeek API 逻辑
    else:
        raise ValueError(f"不支持的模型: {model_name}")

# 方法 2: 调用 DeepSeek API
async def call_deepseek_api(prompt: str, api_key: str = None) -> str:
    """
    直接调用 DeepSeek API 获取响应。
    参数:
        prompt (str): 输入提示词
        api_key (str, optional): DeepSeek API 密钥
    返回:
        模型响应
    """
    api_key = api_key or DEEPSEEK_API_KEY
    if not api_key:
        raise ValueError("DeepSeek API 密钥缺失或无效")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(DEEPSEEK_API_URL, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except httpx.RequestException as e:
            return f"API 调用失败: {str(e)}"

# 方法 3: 测试方法（异步支持）
async def test_model_integration(model, prompt: str):
    """
    测试模型集成并打印响应。
    参数:
        model (object): 模型实例或 API 调用函数
        prompt (str): 输入提示词
    """
    if callable(model):  # 如果是 API 调用函数
        response = await model(prompt) if asyncio.iscoroutinefunction(model) else model(prompt)
        response_text = response
    else:  # 如果是 LangChain 模型
        template = """
        你是一个智能助手，请根据以下问题回答：
        问题: {question}
        提供简洁、准确的回答。
        """
        prompt_obj = PromptTemplate.from_template(template)
        formatted_prompt = prompt_obj.format(question=prompt)
        response = await model.ainvoke(formatted_prompt)  # 使用异步 invoke
        response_text = response.content if hasattr(response, "content") else str(response)

    print(f"提示词: {prompt}")
    print(f"响应: {response_text}")

if __name__ == "__main__":
    nest_asyncio.apply()  # 允许在主线程中使用 asyncio

    # 测试方法
    async def run_tests():
        try:
            openai_api_key = os.getenv("OPENAI_API_KEY", "your_openai_api_key")
            deepseek_api_key = DEEPSEEK_API_KEY

            # 测试 DeepSeek-r1 (本地)
            model_local = initialize_model("deepseek-r1:1.5b")
            await test_model_integration(model_local, "LangChain 和 DeepSeek 有什么关系？")

            # 测试 DeepSeek API
            await test_model_integration(lambda x: call_deepseek_api(x, deepseek_api_key), "你好，请介绍一下自己。")

        except ValueError as e:
            print(f"模型初始化错误: {e}")
        except Exception as e:
            print(f"运行错误: {e}")

    asyncio.run(run_tests())