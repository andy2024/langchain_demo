# 结构化数据输出模型集成

基于 `qwen2.5:1.5b` 和 `deepseek-r1:1.5b` 模型的结构化数据输出系统。

## 功能特性

### 1. 结构化响应输出
- **标准问答**: 基于上下文的结构化问答
- **置信度评分**: 0-1范围的置信度评估
- **关键要点提取**: 自动提取回答中的关键信息
- **引用来源**: 基于上下文的引用追踪
- **额外信息**: 复杂度、领域、后续问题等元数据

### 2. 内容分析功能
- **主题识别**: 自动识别内容主题
- **情感分析**: 积极/消极/中性情感判断
- **内容分类**: 多维度内容分类
- **摘要生成**: 自动生成内容摘要
- **建议推荐**: 基于分析结果的建议

### 3. 多模型支持
- **qwen2.5:1.5b**: 阿里巴巴多语言大模型
- **deepseek-r1:1.5b**: DeepSeek推理模型
- **异步批量处理**: 支持同时调用多个模型
- **结果比较**: 自动比较不同模型的输出

## 安装依赖

```bash
pip install langchain-ollama langchain-core pydantic nest-asyncio
```

## 使用方法

### 基础使用

```python
from model_integration_original_json import invoke_structured_model

# 调用单个模型
context = "LangChain 是一个用于构建 LLM 应用的框架"
question = "LangChain 的主要功能是什么？"

result = invoke_structured_model("qwen2.5:1.5b", context, question)
print(result)
```

### 内容分析

```python
from model_integration_original_json import invoke_analysis_model

content = "人工智能技术正在快速发展..."
result = invoke_analysis_model("deepseek-r1:1.5b", content, "technology_analysis")
print(result)
```

### 异步批量处理

```python
import asyncio
from model_integration_original_json import invoke_models_async

async def main():
    context = "机器学习是人工智能的一个分支"
    question = "机器学习和深度学习有什么区别？"
    
    results = await invoke_models_async(context, question)
    print(results)

asyncio.run(main())
```

## 输出格式

### 结构化响应格式

```json
{
  "answer": "对问题的直接回答",
  "confidence": 0.85,
  "key_points": ["要点1", "要点2", "要点3"],
  "source_references": ["基于上下文的引用1", "基于上下文的引用2"],
  "additional_info": {
    "complexity": "简单/中等/复杂",
    "domain": "相关领域",
    "follow_up_questions": ["后续问题1", "后续问题2"]
  }
}
```

### 分析结果格式

```json
{
  "topic": "主要内容主题",
  "sentiment": "积极/消极/中性",
  "categories": ["类别1", "类别2", "类别3"],
  "summary": "内容摘要",
  "recommendations": ["建议1", "建议2", "建议3"]
}
```

## 运行测试

```bash
# 运行完整测试套件
python model_integration_original_json.py

# 运行单独测试
python test_structured_models.py
```

## 配置要求

1. **Ollama 服务**: 确保 Ollama 在 `http://localhost:11434` 运行
2. **模型安装**: 确保已安装 `qwen2.5:1.5b` 和 `deepseek-r1:1.5b` 模型
3. **Python 版本**: 建议使用 Python 3.8+

## 模型安装命令

```bash
# 安装 qwen2.5:1.5b
ollama pull qwen2.5:1.5b

# 安装 deepseek-r1:1.5b
ollama pull deepseek-r1:1.5b
```

## 错误处理

系统包含完善的错误处理机制：
- **JSON解析错误**: 自动回退到原始响应
- **模型调用错误**: 返回错误信息
- **网络连接错误**: 提供详细的错误描述

## 性能优化

- **异步处理**: 支持并发调用多个模型
- **温度控制**: 可调节生成随机性
- **缓存机制**: 可扩展的响应缓存
- **批量处理**: 高效的批量操作支持

## 扩展功能

系统设计为可扩展的架构，支持：
- 添加新的模型支持
- 自定义输出格式
- 集成更多分析类型
- 添加数据验证规则
