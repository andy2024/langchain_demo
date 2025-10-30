# data_pipeline.py
# 数据管道：加载、清洗、分块文档

from langchain_community.document_loaders import UnstructuredMarkdownLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import os

def check_dependencies():
    """
    检查必要的依赖是否已安装。
    """
    try:
        import unstructured
        import docx2txt
        return True
    except ImportError as e:
        raise ImportError(f"缺少必要依赖: {str(e)}. 请运行 'pip install -r requirements.txt'")

def load_documents(file_paths: list[str]) -> list[Document]:
    """
    加载 Markdown 或 Word 文档。
    """
    check_dependencies()
    docs = []
    for file_path in file_paths:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件 {file_path} 不存在")
        try:
            if file_path.endswith(".md"):
                loader = UnstructuredMarkdownLoader(file_path)
            elif file_path.endswith(".docx"):
                loader = Docx2txtLoader(file_path)
            else:
                raise ValueError(f"不支持的文件类型: {file_path}")
            docs.extend(loader.load())
        except Exception as e:
            raise Exception(f"加载文件 {file_path} 失败: {str(e)}")
    return docs

def preprocess_documents(docs: list[Document], chunk_size: int = 500, chunk_overlap: int = 50) -> list[Document]:
    """
    清洗和分块文档。
    """
    try:
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        return text_splitter.split_documents(docs)
    except Exception as e:
        raise Exception(f"文档分块失败: {str(e)}")