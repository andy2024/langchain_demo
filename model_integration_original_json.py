from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field
from typing import List, Dict, Any
import json
import asyncio
import nest_asyncio

# 应用 nest_asyncio 以支持在 Jupyter 环境中运行异步代码
nest_asyncio.apply()

# 定义模型列表
models = ["qwen2.5:1.5b", "deepseek-r1:1.5b"]

# 定义结构化数据模型
class StructuredResponse(BaseModel):
    """结构化响应模型"""
    answer: str = Field(description="对问题的直接回答")
    confidence: float = Field(description="回答的置信度，范围0-1")
    key_points: List[str] = Field(description="回答中的关键要点列表")
    source_references: List[str] = Field(description="基于上下文的引用来源")
    additional_info: Dict[str, Any] = Field(description="额外的相关信息")

class AnalysisResult(BaseModel):
    """分析结果模型"""
    topic: str = Field(description="分析的主题")
    sentiment: str = Field(description="情感分析结果")
    categories: List[str] = Field(description="内容分类")
    summary: str = Field(description="内容摘要")
    recommendations: List[str] = Field(description="建议或推荐")

# 结构化提示词模板
structured_prompt_template = """
你是一个专业的AI助手，任务是基于提供的上下文回答问题并输出结构化数据。

上下文: {context}
问题: {question}

请严格按照以下JSON格式输出回答：
{{
    "answer": "对问题的直接回答（控制在6句话以内）",
    "confidence": 0.85,
    "key_points": ["要点1", "要点2", "要点3"],
    "source_references": ["基于上下文的引用1", "基于上下文的引用2"],
    "additional_info": {{
        "complexity": "简单/中等/复杂",
        "domain": "相关领域",
        "follow_up_questions": ["可能的后续问题1", "后续问题2"]
    }}
}}

如果无法基于上下文回答，请设置answer为"我不知道"，confidence为0.0。
"""

# 分析类提示词模板
analysis_prompt_template = """
你是一个专业的内容分析师，请对以下内容进行结构化分析。

内容: {content}
分析类型: {analysis_type}

请严格按照以下JSON格式输出分析结果：
{{
    "topic": "主要内容主题",
    "sentiment": "积极/消极/中性",
    "categories": ["类别1", "类别2", "类别3"],
    "summary": "内容摘要（2-3句话）",
    "recommendations": ["建议1", "建议2", "建议3"]
}}
"""

# 创建 PromptTemplate
structured_prompt = PromptTemplate.from_template(structured_prompt_template)
analysis_prompt = PromptTemplate.from_template(analysis_prompt_template)

# 函数：调用指定模型并生成结构化回答
def invoke_structured_model(model_name, context, question):
    """调用模型生成结构化回答"""
    try:
        # 初始化 Ollama 模型
        llm = ChatOllama(
            model=model_name,
            base_url="http://localhost:11434",
            temperature=0.3
        )

        # 构建处理链
        chain = structured_prompt | llm | StrOutputParser()

        # 调用模型
        response = chain.invoke({
            "context": context,
            "question": question
        })

        # 尝试解析JSON响应
        try:
            structured_data = json.loads(response)
            return structured_data
        except json.JSONDecodeError:
            # 如果JSON解析失败，返回原始响应
            return {"raw_response": response, "parse_error": True}

    except Exception as e:
        return {"error": str(e)}

# 函数：调用模型进行内容分析
def invoke_analysis_model(model_name, content, analysis_type="general"):
    """调用模型进行内容分析"""
    try:
        llm = ChatOllama(
            model=model_name,
            base_url="http://localhost:11434",
            temperature=0.3
        )

        chain = analysis_prompt | llm | StrOutputParser()

        response = chain.invoke({
            "content": content,
            "analysis_type": analysis_type
        })

        try:
            analysis_data = json.loads(response)
            return analysis_data
        except json.JSONDecodeError:
            return {"raw_response": response, "parse_error": True}

    except Exception as e:
        return {"error": str(e)}

# 异步版本：批量调用多个模型
async def invoke_models_async(context, question):
    """异步调用所有模型"""
    tasks = []
    for model in models:
        task = asyncio.create_task(
            asyncio.to_thread(invoke_structured_model, model, context, question)
        )
        tasks.append((model, task))
    
    results = {}
    for model, task in tasks:
        try:
            result = await task
            results[model] = result
        except Exception as e:
            results[model] = {"error": str(e)}
    
    return results

# 函数：比较不同模型的回答
def compare_model_responses(results):
    """比较不同模型的回答"""
    print("=" * 80)
    print("模型回答比较")
    print("=" * 80)
    
    for model, result in results.items():
        print(f"\n模型: {model}")
        print("-" * 40)
        
        if "error" in result:
            print(f"错误: {result['error']}")
        elif "parse_error" in result and result["parse_error"]:
            print("原始回答:")
            print(result["raw_response"])
        else:
            print(f"回答: {result.get('answer', 'N/A')}")
            print(f"置信度: {result.get('confidence', 'N/A')}")
            print(f"关键要点: {result.get('key_points', [])}")
            print(f"引用来源: {result.get('source_references', [])}")
            if "additional_info" in result:
                print(f"额外信息: {result['additional_info']}")

# 测试用例
def run_structured_tests():
    """运行结构化数据测试"""
    print("开始结构化数据测试...")
    
    # 测试用例1：基础问答
    context1 = "LangChain 是一个用于构建 LLM 应用的框架，支持与外部数据源和工具集成。它提供了统一的接口来连接不同的语言模型。"
    question1 = "LangChain 的主要功能是什么？"
    
    print(f"\n测试用例1: {question1}")
    results1 = {}
    for model in models:
        print(f"\n调用模型: {model}")
        result = invoke_structured_model(model, context1, question1)
        results1[model] = result
        print(f"结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试用例2：技术分析
    context2 = "DeepSeek-R1 是一个1.5B参数的开源语言模型，具有推理能力。Qwen2.5 是阿里巴巴开发的多语言大模型。"
    question2 = "比较这两个模型的特点"
    
    print(f"\n测试用例2: {question2}")
    results2 = {}
    for model in models:
        print(f"\n调用模型: {model}")
        result = invoke_structured_model(model, context2, question2)
        results2[model] = result
        print(f"结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试用例3：内容分析
    content = "人工智能技术正在快速发展，为各行各业带来了新的机遇和挑战。企业需要积极拥抱AI技术，同时也要注意数据安全和隐私保护。"
    
    print(f"\n测试用例3: 内容分析")
    for model in models:
        print(f"\n调用模型: {model}")
        result = invoke_analysis_model(model, content, "business_analysis")
        print(f"分析结果: {json.dumps(result, ensure_ascii=False, indent=2)}")

# 异步测试函数
async def run_async_tests():
    """运行异步测试"""
    print("开始异步批量测试...")
    
    context = "机器学习是人工智能的一个分支，通过算法让计算机从数据中学习模式。深度学习是机器学习的一个子集，使用神经网络进行学习。"
    question = "机器学习和深度学习有什么区别？"
    
    results = await invoke_models_async(context, question)
    compare_model_responses(results)

if __name__ == "__main__":
    # 运行同步测试
    run_structured_tests()
    
    # 运行异步测试
    print("\n" + "=" * 80)
    asyncio.run(run_async_tests())