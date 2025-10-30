#!/usr/bin/env python3
"""
LLM 数据管道结构化解析器
基于 qwen2.5:1.5b 和 deepseek-r1:1.5b 模型
从数据管道文档中提取和输出结构化数据
"""

from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field
from typing import List, Dict, Any, Optional
import json
import asyncio
import nest_asyncio
import re
from pathlib import Path

# 应用 nest_asyncio 以支持在 Jupyter 环境中运行异步代码
nest_asyncio.apply()

# 定义模型列表
models = ["qwen2.5:1.5b", "deepseek-r1:1.5b"]

# 定义数据管道阶段模型
class PipelineStage(BaseModel):
    """数据管道阶段模型"""
    stage_id: str = Field(description="阶段标识符")
    name: str = Field(description="阶段名称")
    description: str = Field(description="阶段描述")
    tools: List[str] = Field(description="使用的工具列表")
    inputs: List[str] = Field(description="输入数据类型")
    outputs: List[str] = Field(description="输出数据类型")
    dependencies: List[str] = Field(description="依赖的前置阶段")
    complexity: str = Field(description="复杂度评估")
    estimated_time: str = Field(description="预估处理时间")

class LLMModel(BaseModel):
    """LLM模型信息"""
    name: str = Field(description="模型名称")
    provider: str = Field(description="提供商")
    deployment_type: str = Field(description="部署方式")
    capabilities: List[str] = Field(description="模型能力")
    use_cases: List[str] = Field(description="适用场景")

class DataPipeline(BaseModel):
    """完整数据管道模型"""
    pipeline_name: str = Field(description="管道名称")
    description: str = Field(description="管道描述")
    stages: List[PipelineStage] = Field(description="管道阶段列表")
    llm_models: List[LLMModel] = Field(description="支持的LLM模型")
    architecture: str = Field(description="架构类型")
    scalability: str = Field(description="可扩展性评估")
    monitoring: List[str] = Field(description="监控工具")
    optimization_strategies: List[str] = Field(description="优化策略")

# 结构化提示词模板
pipeline_analysis_template = """
你是一个专业的数据管道分析师，请基于提供的LLM数据管道文档，提取并输出结构化信息。

文档内容: {document_content}

请严格按照以下JSON格式输出数据管道信息：
{{
    "pipeline_name": "LLM数据管道",
    "description": "基于LangChain的企业级知识库与智能对话数据管道",
    "stages": [
        {{
            "stage_id": "data_collection",
            "name": "数据采集",
            "description": "从多源获取数据",
            "tools": ["Python Requests", "MySQL Connector", "LangChain DocumentLoaders"],
            "inputs": ["数据库", "API", "文件", "网页"],
            "outputs": ["JSON", "CSV", "文本", "HTML"],
            "dependencies": [],
            "complexity": "中等",
            "estimated_time": "1-2小时"
        }},
        {{
            "stage_id": "data_cleaning",
            "name": "数据清洗与预处理",
            "description": "去除冗余、格式标准化、分句分段",
            "tools": ["LangChain TextSplitter", "正则表达式", "NLTK/Spacy"],
            "inputs": ["原始数据"],
            "outputs": ["结构化文档块"],
            "dependencies": ["data_collection"],
            "complexity": "中等",
            "estimated_time": "2-3小时"
        }},
        {{
            "stage_id": "vectorization",
            "name": "向量化",
            "description": "将文本转化为向量，用于语义检索和匹配",
            "tools": ["LangChain Embeddings", "OpenAI Embeddings", "SentenceTransformers"],
            "inputs": ["结构化文档块"],
            "outputs": ["向量数据库"],
            "dependencies": ["data_cleaning"],
            "complexity": "高",
            "estimated_time": "3-4小时"
        }},
        {{
            "stage_id": "storage_indexing",
            "name": "存储与索引",
            "description": "建立向量索引，便于高效检索",
            "tools": ["FAISS", "Milvus", "Pinecone", "Chroma"],
            "inputs": ["向量数据"],
            "outputs": ["索引化向量数据库"],
            "dependencies": ["vectorization"],
            "complexity": "高",
            "estimated_time": "2-3小时"
        }},
        {{
            "stage_id": "rag_retrieval",
            "name": "检索与增强生成",
            "description": "结合LLM与向量数据库，实现基于知识的回答",
            "tools": ["LangChain RetrievalQA", "ConversationalRetrievalChain"],
            "inputs": ["索引化向量数据库", "用户查询"],
            "outputs": ["基于上下文的智能回答"],
            "dependencies": ["storage_indexing"],
            "complexity": "高",
            "estimated_time": "1-2小时"
        }},
        {{
            "stage_id": "monitoring_optimization",
            "name": "监控与优化",
            "description": "收集日志，分析召回率与回答质量，持续优化",
            "tools": ["LangSmith", "Prometheus", "Grafana"],
            "inputs": ["系统日志", "性能指标"],
            "outputs": ["监控指标", "优化方案"],
            "dependencies": ["rag_retrieval"],
            "complexity": "中等",
            "estimated_time": "持续进行"
        }}
    ],
    "llm_models": [
        {{
            "name": "OpenAI GPT",
            "provider": "OpenAI",
            "deployment_type": "API调用",
            "capabilities": ["文本生成", "对话", "代码生成"],
            "use_cases": ["智能问答", "内容生成", "代码辅助"]
        }},
        {{
            "name": "Qwen",
            "provider": "阿里巴巴",
            "deployment_type": "本地模型/API调用",
            "capabilities": ["多语言支持", "中文优化", "知识问答"],
            "use_cases": ["中文对话", "知识库问答", "多语言应用"]
        }},
        {{
            "name": "Llama",
            "provider": "Meta",
            "deployment_type": "本地模型",
            "capabilities": ["开源", "可定制", "多语言"],
            "use_cases": ["研究开发", "私有部署", "定制化应用"]
        }},
        {{
            "name": "ChatGLM",
            "provider": "智谱AI",
            "deployment_type": "本地模型/API调用",
            "capabilities": ["中文优化", "对话", "推理"],
            "use_cases": ["中文对话", "逻辑推理", "知识问答"]
        }}
    ],
    "architecture": "微服务架构",
    "scalability": "高",
    "monitoring": ["LangSmith", "Prometheus", "Grafana"],
    "optimization_strategies": ["向量索引优化", "缓存策略", "负载均衡", "模型微调"]
}}

请确保输出完整的JSON结构，包含所有阶段和模型的详细信息。
"""

# 阶段详细分析模板
stage_analysis_template = """
你是一个数据管道专家，请对以下数据管道阶段进行详细分析。

阶段信息: {stage_info}
文档内容: {document_content}

请严格按照以下JSON格式输出详细分析：
{{
    "stage_analysis": {{
        "technical_requirements": ["技术要求1", "技术要求2"],
        "performance_metrics": ["性能指标1", "性能指标2"],
        "best_practices": ["最佳实践1", "最佳实践2"],
        "common_challenges": ["常见挑战1", "常见挑战2"],
        "optimization_tips": ["优化建议1", "优化建议2"]
    }},
    "implementation_guide": {{
        "step_by_step": ["步骤1", "步骤2", "步骤3"],
        "code_examples": ["代码示例1", "代码示例2"],
        "configuration": {{"配置项1": "值1", "配置项2": "值2"}},
        "testing_strategy": ["测试策略1", "测试策略2"]
    }},
    "integration_points": {{
        "upstream": ["上游集成点1", "上游集成点2"],
        "downstream": ["下游集成点1", "下游集成点2"],
        "data_flow": "数据流向描述"
    }}
}}
"""

# 创建 PromptTemplate
pipeline_prompt = PromptTemplate.from_template(pipeline_analysis_template)
stage_prompt = PromptTemplate.from_template(stage_analysis_template)

class LLMPipelineParser:
    """LLM数据管道解析器"""
    
    def __init__(self, model_name: str = "qwen2.5:1.5b"):
        """初始化解析器"""
        self.model_name = model_name
        self.llm = ChatOllama(
            model=model_name,
            base_url="http://localhost:11434",
            temperature=0.3
        )
    
    def read_document(self, file_path: str) -> str:
        """读取文档内容"""
        try:
            path = Path(file_path)
            if path.suffix == '.md':
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
            elif path.suffix == '.docx':
                # 对于docx文件，需要特殊处理
                return self._read_docx(file_path)
            else:
                raise ValueError(f"不支持的文件格式: {path.suffix}")
        except Exception as e:
            return f"读取文档失败: {str(e)}"
    
    def _read_docx(self, file_path: str) -> str:
        """读取docx文件（简化版本）"""
        try:
            # 这里需要安装python-docx库
            # pip install python-docx
            from docx import Document
            doc = Document(file_path)
            text = []
            for paragraph in doc.paragraphs:
                text.append(paragraph.text)
            return '\n'.join(text)
        except ImportError:
            return "需要安装python-docx库来读取docx文件: pip install python-docx"
        except Exception as e:
            return f"读取docx文件失败: {str(e)}"
    
    def parse_pipeline_document(self, document_content: str) -> Dict[str, Any]:
        """解析数据管道文档"""
        try:
            chain = pipeline_prompt | self.llm | StrOutputParser()
            response = chain.invoke({"document_content": document_content})
            
            # 尝试解析JSON响应
            try:
                structured_data = json.loads(response)
                return structured_data
            except json.JSONDecodeError:
                return {"raw_response": response, "parse_error": True}
                
        except Exception as e:
            return {"error": str(e)}
    
    def analyze_stage(self, stage_info: str, document_content: str) -> Dict[str, Any]:
        """分析特定阶段"""
        try:
            chain = stage_prompt | self.llm | StrOutputParser()
            response = chain.invoke({
                "stage_info": stage_info,
                "document_content": document_content
            })
            
            try:
                analysis_data = json.loads(response)
                return analysis_data
            except json.JSONDecodeError:
                return {"raw_response": response, "parse_error": True}
                
        except Exception as e:
            return {"error": str(e)}
    
    def extract_structured_data(self, file_path: str) -> Dict[str, Any]:
        """从文档中提取结构化数据"""
        document_content = self.read_document(file_path)
        
        if document_content.startswith("读取文档失败") or document_content.startswith("需要安装"):
            return {"error": document_content}
        
        # 解析整个管道
        pipeline_data = self.parse_pipeline_document(document_content)
        
        # 分析各个阶段
        stage_analyses = {}
        if "stages" in pipeline_data and not pipeline_data.get("parse_error"):
            for stage in pipeline_data["stages"]:
                stage_info = f"阶段: {stage.get('name', '')} - {stage.get('description', '')}"
                analysis = self.analyze_stage(stage_info, document_content)
                stage_analyses[stage.get('stage_id', 'unknown')] = analysis
        
        return {
            "pipeline_data": pipeline_data,
            "stage_analyses": stage_analyses,
            "document_metadata": {
                "file_path": file_path,
                "content_length": len(document_content),
                "model_used": self.model_name
            }
        }

# 批量处理函数
async def process_multiple_models(file_path: str) -> Dict[str, Any]:
    """使用多个模型处理文档"""
    results = {}
    
    for model in models:
        try:
            parser = LLMPipelineParser(model)
            result = parser.extract_structured_data(file_path)
            results[model] = result
        except Exception as e:
            results[model] = {"error": str(e)}
    
    return results

# 比较不同模型的结果
def compare_model_results(results: Dict[str, Any]) -> None:
    """比较不同模型的解析结果"""
    print("=" * 80)
    print("模型解析结果比较")
    print("=" * 80)
    
    for model, result in results.items():
        print(f"\n模型: {model}")
        print("-" * 40)
        
        if "error" in result:
            print(f"错误: {result['error']}")
        else:
            pipeline_data = result.get("pipeline_data", {})
            if pipeline_data.get("parse_error"):
                print("原始响应:")
                print(pipeline_data.get("raw_response", "无响应"))
            else:
                print(f"管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
                print(f"阶段数量: {len(pipeline_data.get('stages', []))}")
                print(f"LLM模型数量: {len(pipeline_data.get('llm_models', []))}")

# 测试函数
def test_pipeline_parser():
    """测试管道解析器"""
    print("开始测试LLM数据管道解析器...")
    
    # 测试文件路径
    md_file = "LLM_Data_Pipeline.md"
    docx_file = "LLM_Data_Pipeline.docx"
    
    # 测试MD文件
    if Path(md_file).exists():
        print(f"\n测试文件: {md_file}")
        parser = LLMPipelineParser("qwen2.5:1.5b")
        result = parser.extract_structured_data(md_file)
        
        print("解析结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 测试DOCX文件
    if Path(docx_file).exists():
        print(f"\n测试文件: {docx_file}")
        parser = LLMPipelineParser("deepseek-r1:1.5b")
        result = parser.extract_structured_data(docx_file)
        
        print("解析结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))

# 异步测试函数
async def test_async_processing():
    """测试异步处理"""
    print("\n开始异步批量处理测试...")
    
    md_file = "LLM_Data_Pipeline.md"
    if Path(md_file).exists():
        results = await process_multiple_models(md_file)
        compare_model_results(results)

if __name__ == "__main__":
    # 运行同步测试
    test_pipeline_parser()
    
    # 运行异步测试
    print("\n" + "=" * 80)
    asyncio.run(test_async_processing())
