import os
from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool

# --- Cấu hình ---
KNOWLEDGE_FILE = "knowledge_base/skills.txt"
VLLM_API_BASE = os.getenv("VLLM_API_BASE")
EMBEDDING_MODEL = os.getenv("VLLM_MODEL", "llama3")
LLM_MODEL = os.getenv("VLLM_MODEL", "llama3")

def create_rag_chain():
    """Tải, xử lý và tạo ra một chuỗi RAG có thể truy vấn."""
    print("Initializing RAG chain...")
    
    # 1. Tải kiến thức
    loader = TextLoader(KNOWLEDGE_FILE, encoding='utf-8')
    documents = loader.load()
    
    # 2. Tách file (Best practice: tách bằng "---")
    text_splitter = CharacterTextSplitter(separator="\n---\n", chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(documents)
    
    # 3. Tạo Embeddings và Vector Store
    print(f"Creating vector store from {len(texts)} documents...")
    if not VLLM_API_BASE:
        raise ValueError("VLLM_API_BASE environment variable is not set for embeddings.")

    embeddings = OpenAIEmbeddings(
        openai_api_base=VLLM_API_BASE,
        openai_api_key="EMPTY",
        model=EMBEDDING_MODEL
    )
    vectorstore = FAISS.from_documents(texts, embeddings)
    
    # 4. Tạo RAG Chain với LangChain 1.0+ pattern
    llm_rag = ChatOpenAI(
        openai_api_base=VLLM_API_BASE,
        openai_api_key="EMPTY",
        model_name=LLM_MODEL,
        temperature=0.1,
        max_tokens=1024
    )
    retriever = vectorstore.as_retriever()
    
    # Create a simple RAG chain using Runnables
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
    
    def format_prompt(inputs):
        return f"Context: {inputs['context']}\n\nQuestion: {inputs['question']}"
    
    # Create the RAG chain
    rag_chain = (
        RunnableParallel({
            "context": retriever | format_docs, 
            "question": RunnablePassthrough()
        })
        | format_prompt
        | llm_rag
        | StrOutputParser()
    )
    
    print("✅ RAG chain and vector store are ready.")
    return rag_chain

# Khởi tạo RAG chain MỘT LẦN khi module này được import
# Đây là một tối ưu hóa quan trọng!
_rag_chain = create_rag_chain()

@tool
def find_support_expert(user_question: str) -> str:
    """
    Use this tool when a user needs technical support or asks about
    a specific technology (like Python, AWS, Azure, K8s, CI/CD, Jenkins, etc.).
    This tool will find the best expert to answer the question.
    """
    print(f"\n--- 🔔 Tool Invoked: find_support_expert (Query: '{user_question}') ---")
    
    # Sửa lại câu hỏi để RAG tập trung vào việc TÌM NGƯỜI
    query_for_rag = (
        f"Based on the knowledge base, who is the expert for '{user_question}'? "
        f"Provide their name, role, and why they are a good match."
    )
    
    # LangChain 1.0+ pattern - invoke with the question directly
    response = _rag_chain.invoke(query_for_rag)
    return response