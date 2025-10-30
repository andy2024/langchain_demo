#!/usr/bin/env python3
"""
测试LLM数据管道结构化解析器
"""

from llm_pipeline_structured_parser import (
    LLMPipelineParser, 
    process_multiple_models, 
    compare_model_results,
    models
)
import asyncio
import json
from pathlib import Path

def test_single_model_parsing():
    """测试单个模型解析"""
    print("=" * 60)
    print("单个模型解析测试")
    print("=" * 60)
    
    # 测试MD文件
    md_file = "LLM_Data_Pipeline.md"
    if Path(md_file).exists():
        print(f"\n测试文件: {md_file}")
        
        for model in models:
            print(f"\n使用模型: {model}")
            print("-" * 40)
            
            parser = LLMPipelineParser(model)
            result = parser.extract_structured_data(md_file)
            
            if "error" in result:
                print(f"错误: {result['error']}")
            else:
                pipeline_data = result.get("pipeline_data", {})
                if pipeline_data.get("parse_error"):
                    print("原始响应:")
                    print(pipeline_data.get("raw_response", "无响应"))
                else:
                    print(f"管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
                    print(f"描述: {pipeline_data.get('description', 'N/A')}")
                    print(f"阶段数量: {len(pipeline_data.get('stages', []))}")
                    print(f"LLM模型数量: {len(pipeline_data.get('llm_models', []))}")
                    
                    # 显示前两个阶段的详细信息
                    stages = pipeline_data.get('stages', [])
                    for i, stage in enumerate(stages[:2]):
                        print(f"\n阶段 {i+1}: {stage.get('name', 'N/A')}")
                        print(f"  描述: {stage.get('description', 'N/A')}")
                        print(f"  工具: {', '.join(stage.get('tools', []))}")
                        print(f"  复杂度: {stage.get('complexity', 'N/A')}")

def test_stage_analysis():
    """测试阶段分析功能"""
    print("\n" + "=" * 60)
    print("阶段分析测试")
    print("=" * 60)
    
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    # 读取文档内容
    with open(md_file, 'r', encoding='utf-8') as f:
        document_content = f.read()
    
    # 测试特定阶段分析
    test_stages = [
        "数据采集 - 从多源获取数据（数据库、API、文件、网页）",
        "向量化 - 将文本转化为向量，用于语义检索和匹配",
        "检索与增强生成 - 结合LLM与向量数据库，实现基于知识的回答"
    ]
    
    for model in models:
        print(f"\n使用模型: {model}")
        print("-" * 40)
        
        parser = LLMPipelineParser(model)
        
        for stage_info in test_stages:
            print(f"\n分析阶段: {stage_info}")
            result = parser.analyze_stage(stage_info, document_content)
            
            if "error" in result:
                print(f"错误: {result['error']}")
            elif result.get("parse_error"):
                print("原始响应:")
                print(result.get("raw_response", "无响应"))
            else:
                stage_analysis = result.get("stage_analysis", {})
                print(f"技术要求: {stage_analysis.get('technical_requirements', [])}")
                print(f"性能指标: {stage_analysis.get('performance_metrics', [])}")
                print(f"最佳实践: {stage_analysis.get('best_practices', [])}")

def test_document_reading():
    """测试文档读取功能"""
    print("\n" + "=" * 60)
    print("文档读取测试")
    print("=" * 60)
    
    parser = LLMPipelineParser("qwen2.5:1.5b")
    
    # 测试MD文件
    md_file = "LLM_Data_Pipeline.md"
    if Path(md_file).exists():
        print(f"\n读取MD文件: {md_file}")
        content = parser.read_document(md_file)
        print(f"内容长度: {len(content)} 字符")
        print(f"前200字符: {content[:200]}...")
    
    # 测试DOCX文件
    docx_file = "LLM_Data_Pipeline.docx"
    if Path(docx_file).exists():
        print(f"\n读取DOCX文件: {docx_file}")
        content = parser.read_document(docx_file)
        print(f"内容: {content}")

def test_structured_output_format():
    """测试结构化输出格式"""
    print("\n" + "=" * 60)
    print("结构化输出格式测试")
    print("=" * 60)
    
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    parser = LLMPipelineParser("qwen2.5:1.5b")
    result = parser.extract_structured_data(md_file)
    
    if "error" in result:
        print(f"错误: {result['error']}")
        return
    
    # 验证输出格式
    pipeline_data = result.get("pipeline_data", {})
    
    if pipeline_data.get("parse_error"):
        print("JSON解析失败，显示原始响应:")
        print(pipeline_data.get("raw_response", "无响应"))
    else:
        print("结构化数据验证:")
        print(f"✓ 管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
        print(f"✓ 描述: {pipeline_data.get('description', 'N/A')}")
        print(f"✓ 架构: {pipeline_data.get('architecture', 'N/A')}")
        print(f"✓ 可扩展性: {pipeline_data.get('scalability', 'N/A')}")
        
        stages = pipeline_data.get('stages', [])
        print(f"✓ 阶段数量: {len(stages)}")
        
        for i, stage in enumerate(stages):
            print(f"  阶段 {i+1}: {stage.get('name', 'N/A')}")
            print(f"    - 工具: {len(stage.get('tools', []))} 个")
            print(f"    - 复杂度: {stage.get('complexity', 'N/A')}")
        
        llm_models = pipeline_data.get('llm_models', [])
        print(f"✓ LLM模型数量: {len(llm_models)}")
        
        for i, model in enumerate(llm_models):
            print(f"  模型 {i+1}: {model.get('name', 'N/A')}")
            print(f"    - 提供商: {model.get('provider', 'N/A')}")
            print(f"    - 部署方式: {model.get('deployment_type', 'N/A')}")

async def test_async_processing():
    """测试异步处理"""
    print("\n" + "=" * 60)
    print("异步批量处理测试")
    print("=" * 60)
    
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    print("使用多个模型并行处理...")
    results = await process_multiple_models(md_file)
    
    print("\n处理结果:")
    for model, result in results.items():
        print(f"\n模型: {model}")
        if "error" in result:
            print(f"  错误: {result['error']}")
        else:
            pipeline_data = result.get("pipeline_data", {})
            if pipeline_data.get("parse_error"):
                print(f"  JSON解析失败")
            else:
                print(f"  管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
                print(f"  阶段数量: {len(pipeline_data.get('stages', []))}")

def main():
    """主测试函数"""
    print("开始LLM数据管道结构化解析器测试")
    print("支持的模型:", models)
    
    # 运行各种测试
    test_document_reading()
    test_single_model_parsing()
    test_stage_analysis()
    test_structured_output_format()
    
    # 运行异步测试
    asyncio.run(test_async_processing())
    
    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)

if __name__ == "__main__":
    main()
