#!/usr/bin/env python3
"""
LLM数据管道结构化解析器使用示例
演示如何使用解析器从文档中提取结构化数据
"""

from llm_pipeline_structured_parser import LLMPipelineParser, process_multiple_models
import asyncio
import json
from pathlib import Path

def example_basic_usage():
    """基础使用示例"""
    print("=" * 60)
    print("基础使用示例")
    print("=" * 60)
    
    # 创建解析器实例
    parser = LLMPipelineParser("qwen2.5:1.5b")
    
    # 解析MD文档
    md_file = "LLM_Data_Pipeline.md"
    if Path(md_file).exists():
        print(f"解析文档: {md_file}")
        result = parser.extract_structured_data(md_file)
        
        if "error" in result:
            print(f"解析失败: {result['error']}")
        else:
            pipeline_data = result["pipeline_data"]
            
            # 显示基本信息
            print(f"管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
            print(f"描述: {pipeline_data.get('description', 'N/A')}")
            print(f"架构: {pipeline_data.get('architecture', 'N/A')}")
            
            # 显示阶段信息
            stages = pipeline_data.get('stages', [])
            print(f"\n数据管道阶段 ({len(stages)} 个):")
            for i, stage in enumerate(stages, 1):
                print(f"{i}. {stage.get('name', 'N/A')}")
                print(f"   描述: {stage.get('description', 'N/A')}")
                print(f"   工具: {', '.join(stage.get('tools', []))}")
                print(f"   复杂度: {stage.get('complexity', 'N/A')}")
                print()
            
            # 显示LLM模型信息
            llm_models = pipeline_data.get('llm_models', [])
            print(f"支持的LLM模型 ({len(llm_models)} 个):")
            for i, model in enumerate(llm_models, 1):
                print(f"{i}. {model.get('name', 'N/A')}")
                print(f"   提供商: {model.get('provider', 'N/A')}")
                print(f"   部署方式: {model.get('deployment_type', 'N/A')}")
                print(f"   能力: {', '.join(model.get('capabilities', []))}")
                print()

def example_stage_analysis():
    """阶段分析示例"""
    print("=" * 60)
    print("阶段分析示例")
    print("=" * 60)
    
    parser = LLMPipelineParser("deepseek-r1:1.5b")
    
    # 读取文档内容
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    with open(md_file, 'r', encoding='utf-8') as f:
        document_content = f.read()
    
    # 分析特定阶段
    stage_info = "数据采集 - 从多源获取数据（数据库、API、文件、网页）"
    print(f"分析阶段: {stage_info}")
    
    result = parser.analyze_stage(stage_info, document_content)
    
    if "error" in result:
        print(f"分析失败: {result['error']}")
    elif result.get("parse_error"):
        print("JSON解析失败，显示原始响应:")
        print(result.get("raw_response", "无响应"))
    else:
        stage_analysis = result.get("stage_analysis", {})
        implementation = result.get("implementation_guide", {})
        integration = result.get("integration_points", {})
        
        print("\n阶段分析结果:")
        print(f"技术要求: {stage_analysis.get('technical_requirements', [])}")
        print(f"性能指标: {stage_analysis.get('performance_metrics', [])}")
        print(f"最佳实践: {stage_analysis.get('best_practices', [])}")
        print(f"常见挑战: {stage_analysis.get('common_challenges', [])}")
        print(f"优化建议: {stage_analysis.get('optimization_tips', [])}")
        
        print("\n实施指南:")
        print(f"步骤: {implementation.get('step_by_step', [])}")
        print(f"配置: {implementation.get('configuration', {})}")
        
        print("\n集成点:")
        print(f"上游: {integration.get('upstream', [])}")
        print(f"下游: {integration.get('downstream', [])}")

def example_export_structured_data():
    """导出结构化数据示例"""
    print("=" * 60)
    print("导出结构化数据示例")
    print("=" * 60)
    
    parser = LLMPipelineParser("qwen2.5:1.5b")
    
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    result = parser.extract_structured_data(md_file)
    
    if "error" in result:
        print(f"解析失败: {result['error']}")
        return
    
    # 导出为JSON文件
    output_file = "pipeline_structured_data.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"结构化数据已导出到: {output_file}")
    
    # 显示导出统计信息
    pipeline_data = result.get("pipeline_data", {})
    if not pipeline_data.get("parse_error"):
        stages = pipeline_data.get('stages', [])
        llm_models = pipeline_data.get('llm_models', [])
        
        print(f"\n导出统计:")
        print(f"- 管道阶段: {len(stages)} 个")
        print(f"- LLM模型: {len(llm_models)} 个")
        print(f"- 阶段分析: {len(result.get('stage_analyses', {}))} 个")
        print(f"- 文档元数据: {result.get('document_metadata', {})}")

async def example_async_processing():
    """异步处理示例"""
    print("=" * 60)
    print("异步处理示例")
    print("=" * 60)
    
    md_file = "LLM_Data_Pipeline.md"
    if not Path(md_file).exists():
        print(f"文件不存在: {md_file}")
        return
    
    print("使用多个模型并行处理文档...")
    results = await process_multiple_models(md_file)
    
    print("\n处理结果比较:")
    for model, result in results.items():
        print(f"\n模型: {model}")
        if "error" in result:
            print(f"  错误: {result['error']}")
        else:
            pipeline_data = result.get("pipeline_data", {})
            if pipeline_data.get("parse_error"):
                print(f"  JSON解析失败")
            else:
                stages = pipeline_data.get('stages', [])
                llm_models = pipeline_data.get('llm_models', [])
                print(f"  管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
                print(f"  阶段数量: {len(stages)}")
                print(f"  LLM模型数量: {len(llm_models)}")
                
                # 显示第一个阶段的详细信息
                if stages:
                    first_stage = stages[0]
                    print(f"  第一个阶段: {first_stage.get('name', 'N/A')}")
                    print(f"    工具数量: {len(first_stage.get('tools', []))}")
                    print(f"    复杂度: {first_stage.get('complexity', 'N/A')}")

def example_custom_analysis():
    """自定义分析示例"""
    print("=" * 60)
    print("自定义分析示例")
    print("=" * 60)
    
    # 创建自定义文档内容
    custom_document = """
    # 自定义数据管道
    
    ## 1. 数据收集
    - 从API获取数据
    - 使用Python requests库
    - 输出JSON格式数据
    
    ## 2. 数据处理
    - 数据清洗和转换
    - 使用pandas库
    - 输出CSV文件
    
    ## 3. 模型训练
    - 使用scikit-learn
    - 训练机器学习模型
    - 输出模型文件
    """
    
    parser = LLMPipelineParser("qwen2.5:1.5b")
    
    # 将自定义文档保存到临时文件
    temp_file = "temp_custom_pipeline.md"
    with open(temp_file, 'w', encoding='utf-8') as f:
        f.write(custom_document)
    
    try:
        result = parser.extract_structured_data(temp_file)
        
        if "error" in result:
            print(f"解析失败: {result['error']}")
        else:
            pipeline_data = result.get("pipeline_data", {})
            if pipeline_data.get("parse_error"):
                print("JSON解析失败，显示原始响应:")
                print(pipeline_data.get("raw_response", "无响应"))
            else:
                print("自定义管道解析结果:")
                print(f"管道名称: {pipeline_data.get('pipeline_name', 'N/A')}")
                print(f"描述: {pipeline_data.get('description', 'N/A')}")
                
                stages = pipeline_data.get('stages', [])
                print(f"\n识别到的阶段 ({len(stages)} 个):")
                for i, stage in enumerate(stages, 1):
                    print(f"{i}. {stage.get('name', 'N/A')}")
                    print(f"   描述: {stage.get('description', 'N/A')}")
                    print(f"   工具: {', '.join(stage.get('tools', []))}")
    
    finally:
        # 清理临时文件
        if Path(temp_file).exists():
            Path(temp_file).unlink()

def main():
    """主函数"""
    print("LLM数据管道结构化解析器使用示例")
    print("=" * 60)
    
    # 运行各种示例
    example_basic_usage()
    example_stage_analysis()
    example_export_structured_data()
    example_custom_analysis()
    
    # 运行异步示例
    asyncio.run(example_async_processing())
    
    print("\n" + "=" * 60)
    print("所有示例运行完成")
    print("=" * 60)

if __name__ == "__main__":
    main()
