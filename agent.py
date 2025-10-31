"""
DB2L AI Agent - A simple AI agent implementation
"""
import os
from typing import Optional, List, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class DB2LAgent:
    """
    A simple AI agent that can interact with users and perform tasks.
    """
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        """
        Initialize the AI agent.
        
        Args:
            api_key: OpenAI API key. If not provided, will try to get from environment.
            model: The model to use for completions.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key must be provided or set in OPENAI_API_KEY environment variable")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        
    def add_system_message(self, content: str):
        """Add a system message to the conversation history."""
        self.conversation_history.append({
            "role": "system",
            "content": content
        })
        
    def add_user_message(self, content: str):
        """Add a user message to the conversation history."""
        self.conversation_history.append({
            "role": "user",
            "content": content
        })
        
    def add_assistant_message(self, content: str):
        """Add an assistant message to the conversation history."""
        self.conversation_history.append({
            "role": "assistant",
            "content": content
        })
        
    def chat(self, message: str, system_prompt: Optional[str] = None) -> str:
        """
        Send a message to the AI agent and get a response.
        
        Args:
            message: The user's message
            system_prompt: Optional system prompt to guide the agent's behavior
            
        Returns:
            The agent's response
        """
        # Add system prompt if provided and conversation is empty
        if system_prompt and not self.conversation_history:
            self.add_system_message(system_prompt)
            
        # Add user message
        self.add_user_message(message)
        
        try:
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history
            )
            
            # Extract the assistant's response
            assistant_message = response.choices[0].message.content
            
            # Check if content is None
            if assistant_message is None:
                assistant_message = ""
            
            # Add to conversation history
            self.add_assistant_message(assistant_message)
            
            return assistant_message
            
        except Exception as e:
            error_message = f"Error communicating with AI: {str(e)}"
            print(error_message)
            return error_message
            
    def reset_conversation(self):
        """Reset the conversation history."""
        self.conversation_history = []
        
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the full conversation history."""
        return self.conversation_history.copy()


def main():
    """
    Main function to demonstrate the AI agent.
    """
    print("DB2L AI Agent - Interactive Mode")
    print("=" * 50)
    print("Type 'quit' or 'exit' to end the conversation")
    print("Type 'reset' to start a new conversation")
    print("=" * 50)
    
    try:
        # Initialize the agent
        agent = DB2LAgent()
        
        # Set a default system prompt once at the start
        system_prompt = "You are a helpful AI assistant. Be concise and friendly."
        first_message = True
        
        while True:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
                
            # Handle special commands
            if user_input.lower() in ['quit', 'exit']:
                print("\nGoodbye!")
                break
                
            if user_input.lower() == 'reset':
                agent.reset_conversation()
                first_message = True
                print("\nConversation reset.")
                continue
                
            # Get response from agent (only pass system_prompt on first message)
            if first_message:
                response = agent.chat(user_input, system_prompt)
                first_message = False
            else:
                response = agent.chat(user_input)
            print(f"\nAgent: {response}")
            
    except ValueError as e:
        print(f"\nError: {e}")
        print("\nPlease set your OpenAI API key in the OPENAI_API_KEY environment variable")
        print("or create a .env file with: OPENAI_API_KEY=your-api-key-here")
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
