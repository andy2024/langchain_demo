from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from pydantic import BaseModel, Field
import json
import os
import ollama

# 检查 FAISS 是否可用
try:
    import faiss
except ImportError:
    raise ImportError("FAISS 模块未安装，请运行 'pip install faiss-cpu' 或 'pip install faiss-gpu'（若支持 GPU）")


# 定义结构化输出格式
class AnswerResponse(BaseModel):
    answer: str = Field(description="模型生成的回答")
    confidence: float = Field(description="回答的可信度，0到1之间")


# 检查模型是否可用
def check_model_available(model_name):
    try:
        ollama.show(model_name)
        return True
    except ollama.ResponseError:
        return False


# 初始化模型
def initialize_model(model_name):
    if not check_model_available(model_name):
        raise Exception(f"模型 {model_name} 未找到，请先运行 'ollama pull {model_name}'")
    try:
        llm = ChatOllama(
            model=model_name,
            base_url="http://localhost:11434",
            temperature=0.3
        )
        return llm
    except Exception as e:
        raise Exception(f"初始化模型 {model_name} 失败: {str(e)}")


# 数据采集
def load_data(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件 {file_path} 不存在")
    try:
        loader = TextLoader(file_path, encoding="utf-8")
        documents = loader.load()
        return documents
    except UnicodeDecodeError as e:
        raise Exception(f"文件编码错误，可能不是 UTF-8 编码: {str(e)}")
    except Exception as e:
        raise Exception(f"数据采集失败: {str(e)}")


# 数据清洗与预处理
def preprocess_data(documents):
    try:
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        chunks = text_splitter.split_documents(documents)
        return chunks
    except Exception as e:
        raise Exception(f"数据清洗失败: {str(e)}")


# 向量化与索引
def create_vector_store(documents, embed_model="nomic-embed-text"):
    if not check_model_available(embed_model):
        raise Exception(f"嵌入模型 {embed_model} 未找到，请先运行 'ollama pull {embed_model}'")
    try:
        embeddings = OllamaEmbeddings(model=embed_model, base_url="http://localhost:11434")
        vector_store = FAISS.from_documents(documents, embeddings)
        return vector_store
    except Exception as e:
        raise Exception(f"向量化失败: {str(e)}")


# 提示词模板
prompt_template = """
你是一个专业的AI助手，任务是基于提供的上下文回答用户的问题，并以 JSON 格式返回结果。
上下文: {context}
问题: {question}
请按照以下 JSON 格式返回：
```json
{{
    "answer": "回答内容",
    "confidence": 0.9
}}
```
"""


# 调用模型并生成结构化输出
def invoke_rag_pipeline(question, vector_store, model_name="gpt-oss:20b"):
    try:
        # 初始化模型
        llm = initialize_model(model_name)

        # 创建提示词模板
        prompt = PromptTemplate.from_template(prompt_template)

        # 检索相关文档
        retriever = vector_store.as_retriever(search_kwargs={"k": 3})
        relevant_docs = retriever.invoke(question)
        context = "\n".join([doc.page_content for doc in relevant_docs])

        # 尝试结构化输出
        try:
            structured_llm = llm.with_structured_output(AnswerResponse)
            response = structured_llm.invoke(prompt.format(context=context, question=question))
            return response.model_dump()
        except Exception as e:
            # 回退到文本解析
            print(f"警告: 模型 {model_name} 不支持结构化输出，尝试文本解析: {str(e)}")
            chain = prompt | llm | StrOutputParser()
            raw_response = chain.invoke({"context": context, "question": question})

            try:
                json_response = json.loads(raw_response.strip())
                return AnswerResponse(**json_response).model_dump()
            except json.JSONDecodeError:
                return {"error": "无法解析模型输出为 JSON", "raw_output": raw_response}

    except Exception as e:
        return {"error": f"调用模型失败: {str(e)}"}


# 主函数
def main():
    # 支持的模型
    models = ["qwen2.5:1.5b", "deepseek-r1:1.5b"]

    # 数据管道流程
    file_path = r"D:\project\langchain_demo\LLM_Data_Pipeline.md"

    # 1. 数据采集
    print("正在采集数据...")
    documents = load_data(file_path)

    # 2. 数据清洗
    print("正在清洗数据...")
    chunks = preprocess_data(documents)

    # 3. 向量化与索引
    print("正在向量化数据...")
    vector_store = create_vector_store(chunks)

    # 4. 测试问题
    question = "LLM 数据管道支持哪些工具用于数据采集？"

    # 5. 对每个模型执行 RAG
    for model in models:
        print(f"\n调用模型: {model}")
        response = invoke_rag_pipeline(question, vector_store, model)
        print("模型输出:")
        print(json.dumps(response, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()