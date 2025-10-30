#!/usr/bin/env python3
"""
测试结构化数据输出的脚本
基于 qwen2.5:1.5b 和 deepseek-r1:1.5b 模型
"""

from model_integration_original_json import (
    invoke_structured_model, 
    invoke_analysis_model,
    run_structured_tests,
    run_async_tests,
    models
)
import asyncio
import json

def test_single_model():
    """测试单个模型的结构化输出"""
    print("=" * 60)
    print("单个模型测试")
    print("=" * 60)
    
    context = "LangChain 是一个强大的框架，用于构建基于大语言模型的应用程序。它提供了统一的接口来连接不同的语言模型、数据源和工具。"
    question = "LangChain 的核心价值是什么？"
    
    for model in models:
        print(f"\n测试模型: {model}")
        print("-" * 40)
        
        result = invoke_structured_model(model, context, question)
        print("结构化输出:")
        print(json.dumps(result, ensure_ascii=False, indent=2))

def test_analysis_functionality():
    """测试内容分析功能"""
    print("\n" + "=" * 60)
    print("内容分析测试")
    print("=" * 60)
    
    content = """
    人工智能技术正在快速发展，特别是在自然语言处理领域。
    大型语言模型如GPT、BERT等已经能够理解和生成人类语言。
    这些技术为各行各业带来了新的机遇，但也带来了挑战，
    包括数据隐私、算法偏见等问题需要解决。
    """
    
    for model in models:
        print(f"\n分析模型: {model}")
        print("-" * 40)
        
        result = invoke_analysis_model(model, content, "technology_analysis")
        print("分析结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))

def test_error_handling():
    """测试错误处理"""
    print("\n" + "=" * 60)
    print("错误处理测试")
    print("=" * 60)
    
    # 测试无效上下文
    context = ""
    question = "这是一个测试问题"
    
    for model in models:
        print(f"\n测试模型: {model} (空上下文)")
        print("-" * 40)
        
        result = invoke_structured_model(model, context, question)
        print("结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))

def main():
    """主函数"""
    print("开始结构化数据模型测试")
    print("支持的模型:", models)
    
    # 运行各种测试
    test_single_model()
    test_analysis_functionality()
    test_error_handling()
    
    # 运行完整的测试套件
    print("\n" + "=" * 60)
    print("运行完整测试套件")
    print("=" * 60)
    
    run_structured_tests()
    
    # 运行异步测试
    print("\n" + "=" * 60)
    print("运行异步测试")
    print("=" * 60)
    
    asyncio.run(run_async_tests())

if __name__ == "__main__":
    main()
