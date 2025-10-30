#!/usr/bin/env python3
"""
测试优化后的LLM数据管道
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm_data_pipeline import main

if __name__ == "__main__":
    print("开始测试优化后的LLM数据管道...")
    print("=" * 60)
    
    try:
        exit_code = main()
        if exit_code == 0:
            print("\n✅ 测试成功完成")
        else:
            print(f"\n❌ 测试失败，退出代码: {exit_code}")
    except Exception as e:
        print(f"\n❌ 测试过程中发生异常: {str(e)}")
        sys.exit(1)
