# DB2L AI Agent

A simple and flexible AI agent implementation using OpenAI's API.

## Features

- 🤖 Easy-to-use AI agent interface
- 💬 Conversation history management
- 🔄 Reset and restart conversations
- 🎯 Customizable system prompts
- 📝 Simple Python API

## Installation

1. Clone the repository:
```bash
git clone https://github.com/debug2live/db2l-ai-agent.git
cd db2l-ai-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your OpenAI API key:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Usage

### Interactive Mode

Run the agent in interactive mode:

```bash
python agent.py
```

This will start an interactive chat session where you can talk to the AI agent.

### Programmatic Usage

```python
from agent import DB2LAgent

# Initialize the agent
agent = DB2LAgent()

# Send a message with a system prompt
response = agent.chat(
    "What is the capital of France?",
    system_prompt="You are a helpful geography assistant."
)
print(response)

# Continue the conversation (context is maintained)
response = agent.chat("What about Germany?")
print(response)

# Reset the conversation
agent.reset_conversation()
```

### Examples

Run the example scripts:

```bash
python example.py
```

## Configuration

The agent can be configured using environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key (required)

You can also pass configuration directly:

```python
agent = DB2LAgent(
    api_key="your-api-key",
    model="gpt-4"  # or "gpt-3.5-turbo"
)
```

## API Reference

### DB2LAgent

#### `__init__(api_key: Optional[str] = None, model: str = "gpt-3.5-turbo")`

Initialize the AI agent.

**Parameters:**
- `api_key`: OpenAI API key. If not provided, will try to get from `OPENAI_API_KEY` environment variable.
- `model`: The model to use for completions (default: "gpt-3.5-turbo")

#### `chat(message: str, system_prompt: Optional[str] = None) -> str`

Send a message to the AI agent and get a response.

**Parameters:**
- `message`: The user's message
- `system_prompt`: Optional system prompt to guide the agent's behavior

**Returns:**
- The agent's response as a string

#### `reset_conversation()`

Reset the conversation history.

#### `get_conversation_history() -> List[Dict[str, str]]`

Get the full conversation history.

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.