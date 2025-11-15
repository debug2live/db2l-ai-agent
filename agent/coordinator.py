import os
from langchain_openai import ChatOpenAI
from langchain_classic.agents import initialize_agent, AgentType
from .tools import find_support_expert # Import công cụ từ file tools.py

# --- Cấu hình ---
VLLM_API_BASE = os.getenv("VLLM_API_BASE")
AGENT_MODEL = os.getenv("VLLM_MODEL", "llama3") # Lấy model từ env var, nếu không có thì mặc định là llama3

def clean_agent_response(response_text):
    """Clean up agent response to extract meaningful content"""
    if not response_text:
        return "I couldn't process your request properly. Please try again."
    
    # Look for Final Answer pattern
    if "Final Answer:" in response_text:
        return response_text.split("Final Answer:")[-1].strip()
    
    # Look for the last complete sentence that makes sense
    lines = response_text.split('\n')
    meaningful_lines = []
    
    for line in lines:
        line = line.strip()
        if line and not any(keyword in line.lower() for keyword in [
            'thought:', 'action:', 'observation:', 'action input:', 'entering new'
        ]):
            # Skip lines that are clearly part of the reasoning process
            if not line.startswith('---') and not line.startswith('>'):
                meaningful_lines.append(line)
    
    if meaningful_lines:
        return ' '.join(meaningful_lines)
    
    # If no meaningful content found, provide a fallback
    return "I'm working on finding the right expert to help you with your request."

def create_agent_executor():
    """Tạo ra Agent Executor hoàn chỉnh."""
    print("Initializing Agent Coordinator...")

    if not VLLM_API_BASE:
        raise ValueError("VLLM_API_BASE environment variable is not set.")
    
    # 1. Khởi tạo LLM (Bộ não)
    llm_agent = ChatOpenAI(
        openai_api_base=VLLM_API_BASE,
        openai_api_key="EMPTY", # vLLM không yêu cầu API key
        model_name=AGENT_MODEL,
        temperature=0.1,
        max_tokens=1024,
        timeout=30  # 30 second timeout per LLM call
    )

    # 2. Danh sách công cụ
    tools = [find_support_expert]

    # 3. Tạo Agent với initialize_agent (compatible với basic LLMs)
    agent_executor = initialize_agent(
        tools=tools,
        llm=llm_agent,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=False,  # Disable verbose to get cleaner output
        handle_parsing_errors=True,
        max_iterations=2,  # Limit to 2 iterations to prevent loops
        early_stopping_method="generate",  # Stop early if possible
        max_execution_time=60  # 60 second timeout for entire execution
    )
    
    print("🚀 Agent Coordinator is ready!")
    return agent_executor