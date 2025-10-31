from langchain_community.llms import Ollama
from langchain_classic.agents import initialize_agent, AgentType
from .tools import find_support_expert # Import công cụ từ file tools.py

# --- Cấu hình ---
AGENT_MODEL = "llama3" # Phải là mô hình thông minh (llama3, gemma:7b, etc.)

def create_agent_executor():
    """Tạo ra Agent Executor hoàn chỉnh."""
    print("Initializing Agent Coordinator...")
    
    # 1. Khởi tạo LLM (Bộ não)
    llm_agent = Ollama(model=AGENT_MODEL)

    # 2. Danh sách công cụ
    tools = [find_support_expert]

    # 3. Tạo Agent với initialize_agent (compatible với basic LLMs)
    agent_executor = initialize_agent(
        tools=tools,
        llm=llm_agent,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True,
        handle_parsing_errors=True
    )
    
    print("🚀 Agent Coordinator is ready!")
    return agent_executor