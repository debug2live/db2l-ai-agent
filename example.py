"""
Example usage of the DB2L AI Agent
"""
from agent import DB2LAgent
import os

def example_basic_usage():
    """Example of basic agent usage"""
    print("Example 1: Basic Usage")
    print("-" * 50)
    
    # For this example to work, you need to set OPENAI_API_KEY environment variable
    if not os.getenv("OPENAI_API_KEY"):
        print("Note: Set OPENAI_API_KEY environment variable to run this example")
        return
    
    try:
        # Create an agent
        agent = DB2LAgent()
        
        # Send a message
        response = agent.chat(
            "What is the capital of France?",
            system_prompt="You are a helpful geography assistant."
        )
        print(f"Agent: {response}\n")
        
    except Exception as e:
        print(f"Error: {e}\n")


def example_conversation():
    """Example of a multi-turn conversation"""
    print("Example 2: Multi-turn Conversation")
    print("-" * 50)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("Note: Set OPENAI_API_KEY environment variable to run this example")
        return
    
    try:
        # Create an agent
        agent = DB2LAgent()
        
        # Set initial system prompt
        system_prompt = "You are a helpful coding assistant."
        
        # First message
        response1 = agent.chat("What is Python?", system_prompt)
        print(f"User: What is Python?")
        print(f"Agent: {response1}\n")
        
        # Follow-up message (context maintained)
        response2 = agent.chat("Can you show me a simple example?")
        print(f"User: Can you show me a simple example?")
        print(f"Agent: {response2}\n")
        
    except Exception as e:
        print(f"Error: {e}\n")


def example_reset_conversation():
    """Example of resetting conversation"""
    print("Example 3: Reset Conversation")
    print("-" * 50)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("Note: Set OPENAI_API_KEY environment variable to run this example")
        return
    
    try:
        # Create an agent
        agent = DB2LAgent()
        
        # First conversation
        agent.chat("My name is Alice")
        print("User: My name is Alice")
        
        response1 = agent.chat("What's my name?")
        print(f"User: What's my name?")
        print(f"Agent: {response1}\n")
        
        # Reset and try again
        agent.reset_conversation()
        print("[ Conversation Reset ]")
        
        response2 = agent.chat("What's my name?")
        print(f"User: What's my name?")
        print(f"Agent: {response2}\n")
        
    except Exception as e:
        print(f"Error: {e}\n")


if __name__ == "__main__":
    print("DB2L AI Agent - Examples")
    print("=" * 50)
    print()
    
    example_basic_usage()
    print()
    
    example_conversation()
    print()
    
    example_reset_conversation()
