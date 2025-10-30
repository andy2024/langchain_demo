from langchain_community.chat_models import ChatOpenAI
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader, SQLDatabaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.agents import initialize_agent, Tool
from langchain.tools import tool
import os

# 选择模型
use_local = os.getenv("USE_LOCAL_MODEL", "True").lower() == "true"
if use_local:
    llm = ChatOllama(model="deepseek-r1:1.5b", base_url="http://localhost:11434", temperature=0.3)
else:
    llm = ChatOpenAI(model="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))

# 数据管道
pdf_loader = PyPDFLoader("enterprise_policy.pdf")
pdf_docs = pdf_loader.load()
db = SQLDatabase.from_uri("sqlite:///enterprise.db")
db_loader = SQLDatabaseLoader(db, query="SELECT * FROM policies")
db_docs = db_loader.load()

# 向量存储
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
all_docs = pdf_docs + db_docs
chunks = text_splitter.split_documents(all_docs)
embeddings = OllamaEmbeddings(model="deepseek-r1:1.5b", base_url="http://localhost:11434")
vectorstore = FAISS.from_documents(chunks, embeddings)

# 链和代理
qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=vectorstore.as_retriever())

@tool
def search_policy(query: str) -> str:
    """搜索公司政策"""
    return qa_chain.run(query)

tools = [search_policy]
agent = initialize_agent(tools, llm, agent_type="zero-shot-react-description")

# 测试
query = "最新的休假政策是什么？"
response = agent.run(query)
print(response)

