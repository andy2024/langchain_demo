# LLM数据管道结构化解析器

基于 `qwen2.5:1.5b` 和 `deepseek-r1:1.5b` 模型的智能文档解析系统，专门用于从LLM数据管道文档中提取和输出结构化数据。

## 功能特性

### 1. 智能文档解析
- **多格式支持**: 支持Markdown(.md)和Word文档(.docx)格式
- **结构化提取**: 自动从文档中提取数据管道信息
- **多模型支持**: 支持qwen2.5和deepseek-r1模型并行处理
- **错误处理**: 完善的错误处理和回退机制

### 2. 数据管道分析
- **阶段识别**: 自动识别数据管道的各个阶段
- **工具提取**: 提取每个阶段使用的工具和技术
- **依赖关系**: 分析阶段间的依赖关系
- **复杂度评估**: 评估每个阶段的实现复杂度

### 3. LLM模型集成
- **模型信息提取**: 提取支持的LLM模型信息
- **能力分析**: 分析模型的能力和适用场景
- **部署方式**: 识别模型的部署方式
- **提供商信息**: 提取模型提供商信息

### 4. 深度分析功能
- **阶段详细分析**: 对特定阶段进行深度分析
- **技术要求**: 提取技术要求和性能指标
- **最佳实践**: 提供实施建议和最佳实践
- **集成指导**: 提供集成点和实施指南

## 安装依赖

```bash
pip install langchain-ollama langchain-core pydantic nest-asyncio
pip install python-docx  # 用于读取Word文档
```

## 快速开始

### 基础使用

```python
from llm_pipeline_structured_parser import LLMPipelineParser

# 创建解析器
parser = LLMPipelineParser("qwen2.5:1.5b")

# 解析文档
result = parser.extract_structured_data("LLM_Data_Pipeline.md")

# 查看结果
pipeline_data = result["pipeline_data"]
print(f"管道名称: {pipeline_data['pipeline_name']}")
print(f"阶段数量: {len(pipeline_data['stages'])}")
```

### 阶段分析

```python
# 分析特定阶段
stage_info = "数据采集 - 从多源获取数据"
analysis = parser.analyze_stage(stage_info, document_content)

# 查看分析结果
stage_analysis = analysis["stage_analysis"]
print(f"技术要求: {stage_analysis['technical_requirements']}")
print(f"最佳实践: {stage_analysis['best_practices']}")
```

### 异步批量处理

```python
import asyncio
from llm_pipeline_structured_parser import process_multiple_models

async def main():
    results = await process_multiple_models("LLM_Data_Pipeline.md")
    for model, result in results.items():
        print(f"模型 {model}: {result['pipeline_data']['pipeline_name']}")

asyncio.run(main())
```

## 输出格式

### 数据管道结构

```json
{
  "pipeline_name": "LLM数据管道",
  "description": "基于LangChain的企业级知识库与智能对话数据管道",
  "stages": [
    {
      "stage_id": "data_collection",
      "name": "数据采集",
      "description": "从多源获取数据",
      "tools": ["Python Requests", "MySQL Connector", "LangChain DocumentLoaders"],
      "inputs": ["数据库", "API", "文件", "网页"],
      "outputs": ["JSON", "CSV", "文本", "HTML"],
      "dependencies": [],
      "complexity": "中等",
      "estimated_time": "1-2小时"
    }
  ],
  "llm_models": [
    {
      "name": "OpenAI GPT",
      "provider": "OpenAI",
      "deployment_type": "API调用",
      "capabilities": ["文本生成", "对话", "代码生成"],
      "use_cases": ["智能问答", "内容生成", "代码辅助"]
    }
  ],
  "architecture": "微服务架构",
  "scalability": "高",
  "monitoring": ["LangSmith", "Prometheus", "Grafana"],
  "optimization_strategies": ["向量索引优化", "缓存策略", "负载均衡", "模型微调"]
}
```

### 阶段分析结构

```json
{
  "stage_analysis": {
    "technical_requirements": ["技术要求1", "技术要求2"],
    "performance_metrics": ["性能指标1", "性能指标2"],
    "best_practices": ["最佳实践1", "最佳实践2"],
    "common_challenges": ["常见挑战1", "常见挑战2"],
    "optimization_tips": ["优化建议1", "优化建议2"]
  },
  "implementation_guide": {
    "step_by_step": ["步骤1", "步骤2", "步骤3"],
    "code_examples": ["代码示例1", "代码示例2"],
    "configuration": {"配置项1": "值1", "配置项2": "值2"},
    "testing_strategy": ["测试策略1", "测试策略2"]
  },
  "integration_points": {
    "upstream": ["上游集成点1", "上游集成点2"],
    "downstream": ["下游集成点1", "下游集成点2"],
    "data_flow": "数据流向描述"
  }
}
```

## 使用示例

### 1. 基础解析示例

```python
# 运行基础解析
python example_pipeline_usage.py
```

### 2. 测试示例

```python
# 运行测试
python test_pipeline_parser.py
```

### 3. 自定义文档解析

```python
from llm_pipeline_structured_parser import LLMPipelineParser

# 创建自定义文档
custom_doc = """
# 我的数据管道
## 1. 数据收集
- 使用API获取数据
## 2. 数据处理
- 清洗和转换数据
"""

# 保存并解析
with open("custom_pipeline.md", "w") as f:
    f.write(custom_doc)

parser = LLMPipelineParser("qwen2.5:1.5b")
result = parser.extract_structured_data("custom_pipeline.md")
```

## 配置要求

1. **Ollama服务**: 确保Ollama在`http://localhost:11434`运行
2. **模型安装**: 确保已安装所需模型
   ```bash
   ollama pull qwen2.5:1.5b
   ollama pull deepseek-r1:1.5b
   ```
3. **Python版本**: 建议使用Python 3.8+

## 文件结构

```
├── llm_pipeline_structured_parser.py  # 主解析器
├── test_pipeline_parser.py            # 测试脚本
├── example_pipeline_usage.py          # 使用示例
├── README_pipeline_parser.md          # 说明文档
├── LLM_Data_Pipeline.md               # 示例文档
└── LLM_Data_Pipeline.docx             # 示例文档
```

## 高级功能

### 1. 多模型比较
```python
# 比较不同模型的解析结果
from llm_pipeline_structured_parser import compare_model_results

results = await process_multiple_models("document.md")
compare_model_results(results)
```

### 2. 数据导出
```python
# 导出结构化数据
import json

result = parser.extract_structured_data("document.md")
with open("output.json", "w") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
```

### 3. 批量处理
```python
# 批量处理多个文档
documents = ["doc1.md", "doc2.md", "doc3.md"]
results = []

for doc in documents:
    result = parser.extract_structured_data(doc)
    results.append(result)
```

## 错误处理

系统包含完善的错误处理机制：
- **文档读取错误**: 自动检测文件格式和编码
- **JSON解析错误**: 回退到原始响应
- **模型调用错误**: 提供详细错误信息
- **网络连接错误**: 自动重试和超时处理

## 性能优化

- **异步处理**: 支持并发处理多个模型
- **缓存机制**: 可扩展的响应缓存
- **批量操作**: 高效的批量文档处理
- **内存管理**: 优化的内存使用

## 扩展功能

系统设计为可扩展的架构，支持：
- 添加新的文档格式支持
- 自定义输出格式
- 集成更多分析类型
- 添加数据验证规则
- 支持更多LLM模型

## 故障排除

### 常见问题

1. **模型未找到**: 确保Ollama服务运行且模型已安装
2. **JSON解析失败**: 检查模型响应格式，可能需要调整提示词
3. **文档读取失败**: 检查文件路径和格式支持
4. **内存不足**: 减少并发处理数量或增加系统内存

### 调试模式

```python
# 启用详细日志
import logging
logging.basicConfig(level=logging.DEBUG)

parser = LLMPipelineParser("qwen2.5:1.5b")
result = parser.extract_structured_data("document.md")
```
