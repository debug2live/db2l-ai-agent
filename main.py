from agent.coordinator import create_agent_executor

def main():
    # Khởi tạo agent (bao gồm cả RAG tool)
    # Tất cả quá trình tải mô hình và xử lý file chỉ xảy ra 1 lần ở đây
    agent_executor = create_agent_executor()
    
    print("\n" + "="*50)
    print("Welcome to the db2l-ai-agent! (Type 'exit' to quit)")
    print("="*50 + "\n")

    try:
        while True:
            # Lấy input từ người dùng
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Agent: Goodbye!")
                break
            
            if not user_input.strip():
                continue

            # Gọi Agent
            print("Agent: ... (Thinking) ...")
            response = agent_executor.invoke({
                "input": user_input
            })
            
            print(f"\nAgent: {response['output']}\n")

    except KeyboardInterrupt:
        print("\nAgent: Shutting down...")

if __name__ == "__main__":
    main()