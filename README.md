# 🤖 DB2L AI Agent

> An intelligent Technical Support Coordinator powered by LangChain and RAG (Retrieval-Augmented Generation)

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Classic-green.svg)](https://python.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-llama3-orange.svg)](https://ollama.ai/)

## 📖 What is this?

**DB2L AI Agent** is a smart, conversational AI assistant that helps route technical support requests to the right expert on your team. Instead of manually searching through documentation or asking multiple people, you simply describe your problem, and the agent will:

1. 🧠 **Understand** your technical question using natural language processing
2. 🔍 **Search** through a knowledge base of team expertise using RAG
3. 👤 **Recommend** the best person to help with your specific issue
4. 💬 **Respond** in a friendly, helpful manner

### Key Features

- ✨ **Intelligent Routing**: Automatically matches technical questions with the right expert
- 🗂️ **RAG-Powered**: Uses vector embeddings (FAISS) for semantic search
- 🔄 **Tool-Calling Agent**: Decides when to use tools vs. responding directly
- 🦙 **Local LLM**: Runs entirely on Ollama (privacy-friendly, no API costs)
- 🎯 **Domain-Specific**: Customizable knowledge base for your team's expertise

---

## 🏗️ Architecture & Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INPUT                              │
│              "Help! Jenkins pipeline is failing"                │
└──────────────────────┬──────────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AGENT COORDINATOR                            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  LangChain Agent (ZERO_SHOT_REACT_DESCRIPTION)           │  │
│  │  - Analyzes user intent                                  │  │
│  │  - Decides: Use tool OR respond directly                 │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────────────────────┬────────────────────┬────────────────────┘
                        │                    │
         Technical Q?   │                    │   General chat?
              YES       │                    │        NO
                        ▼                    ▼
    ┌───────────────────────────┐   ┌──────────────────┐
    │   TOOL: find_support_     │   │  Direct Response │
    │        expert()           │   │  "Hello! How can │
    │                           │   │   I help you?"   │
    └───────────┬───────────────┘   └──────────────────┘
                │
                ▼
    ┌───────────────────────────────────────────────┐
    │         RAG CHAIN (Retrieval-Augmented        │
    │              Generation)                      │
    │  ┌─────────────────────────────────────────┐ │
    │  │ 1. Embed user question (Ollama)         │ │
    │  │ 2. Search FAISS vector store            │ │
    │  │ 3. Retrieve relevant expert profiles    │ │
    │  │ 4. Generate contextualized answer       │ │
    │  └─────────────────────────────────────────┘ │
    └───────────────────┬───────────────────────────┘
                        │
                        ▼
    ┌───────────────────────────────────────────────┐
    │         KNOWLEDGE BASE (FAISS)                │
    │  ┌─────────────────────────────────────────┐ │
    │  │ Vector Store with Team Expertise:       │ │
    │  │  • Tony Stark (AWS/Azure)               │ │
    │  │  • Tom Riddle (Jenkins/On-Prem)         │ │
    │  │  • Ken Kaneki (Kubernetes/GitLab)       │ │
    │  │  • Jenny Wakeman (Python/FastAPI)       │ │
    │  └─────────────────────────────────────────┘ │
    └───────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                       AGENT RESPONSE                            │
│  "For Jenkins issues, contact Tom Riddle (Senior DevOps).      │
│   He specializes in Jenkins and on-premise CI/CD pipelines."   │
└─────────────────────────────────────────────────────────────────┘
```

### 🔧 Component Breakdown

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Agent Coordinator** | LangChain Classic | Orchestrates decision-making and tool usage |
| **RAG Chain** | LangChain + FAISS | Semantic search over expert knowledge |
| **LLM** | Ollama (llama3) | Language understanding and generation |
| **Embeddings** | OllamaEmbeddings | Convert text to vectors for similarity search |
| **Vector Store** | FAISS | Fast similarity search in embedding space |
| **Knowledge Base** | Text file | Team expertise database |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.13+** installed
- **Ollama** installed and running locally ([Download here](https://ollama.ai/))
- **llama3 model** pulled in Ollama

```bash
# Install Ollama (macOS)
brew install ollama

# Start Ollama service
ollama serve

# Pull the llama3 model
ollama pull llama3
```

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/debug2live/db2l-ai-agent.git
   cd db2l-ai-agent
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Usage

### Running the Agent

Simply run the main script:

```bash
python main.py
```

You'll see:

```
Initializing RAG chain...
Creating vector store from 4 documents...
✅ RAG chain and vector store are ready.
Initializing Agent Coordinator...
🚀 Agent Coordinator is ready!

==================================================
Welcome to the db2l-ai-agent! (Type 'exit' to quit)
==================================================

You: 
```

### Example Interactions

#### 🔹 Technical Question
```
You: My Kubernetes pod keeps crashing, help!
Agent: ... (Thinking) ...

Agent: For Kubernetes-related problems, I recommend contacting Ken Kaneki.
He is a DevOps Specialist (Cloud-Native) with expertise in Kubernetes (K8s),
Docker, GitLab CI, ArgoCD, and GitOps. Ken manages our K8s cluster and can
help with pod errors, scaling, and deployments.
```

#### 🔹 General Greeting
```
You: Hello!
Agent: Hello! I'm your Technical Support Coordinator. How can I help you today?
```

#### 🔹 Cloud Architecture Question
```
You: Need help with AWS S3 bucket policies
Agent: ... (Thinking) ...

Agent: For AWS-related questions, Tony Stark is your best resource. He's our
Cloud Infrastructure Architect with 10 years of experience on AWS and Azure.
Tony can help with AWS (EC2, S3, RDS, VPC), cloud architecture, and network
security issues.
```

---

## 📁 Project Structure

```
db2l-ai-agent/
│
├── main.py                      # Entry point - runs the interactive agent
├── api.py                       # FastAPI server for REST API
├── test_api.py                  # API testing client
├── setup.sh                     # Setup script for dependencies
│
├── agent/
│   ├── coordinator.py           # Agent orchestration & initialization
│   └── tools.py                 # RAG tool & knowledge base loader
│
├── knowledge_base/
│   └── skills.txt               # Team expertise database (customizable)
│
├── requirements.txt             # Python dependencies
├── Dockerfile                   # Docker configuration
├── docker-compose.yml          # Docker Compose setup
├── API_DOCS.md                  # Detailed API documentation
├── .gitignore                   # Git ignore patterns
└── README.md                    # This file
```

---

## 🎨 Customization

### Adding New Team Members

Edit `knowledge_base/skills.txt` and add entries in this format:

```
---
Name: Your Expert Name
Role: Their Job Title
Expertise:
Describe their background and experience here.
Specific Skills: Tool1, Tool2, Technology1, Technology2.
Contact for:
- Specific problem type 1
- Specific problem type 2
- Specific problem type 3
```

> **Note**: Separate each expert entry with `---` (this is used as the document splitter)

### Changing the LLM Model

In `agent/coordinator.py` and `agent/tools.py`, change:

```python
AGENT_MODEL = "llama3"      # Change to: gemma:7b, mistral, etc.
EMBEDDING_MODEL = "llama3"  # Should match or be compatible
LLM_MODEL = "llama3"
```

Make sure the model is available in Ollama:
```bash
ollama list
```

### Adjusting Agent Behavior

Modify the system prompt in `agent/coordinator.py`:

```python
# In initialize_agent, the prompt is implicit but you can customize
# by switching agent types or adding custom prompts
```

---

## 🌐 API Usage

### FastAPI REST API

The agent can also be used as a REST API service using FastAPI:

#### Starting the API Server

```bash
# Install additional dependencies
pip install fastapi "uvicorn[standard]" requests

# Run the API server
python api.py
```

The API will be available at `http://localhost:8000`

#### API Endpoints

##### 1. **Query Agent** - `POST /query`
Send a question to the AI agent:

```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"message": "My Kubernetes pod keeps crashing, help!"}'
```

Response:
```json
{
  "response": "For Kubernetes-related problems, I recommend contacting Ken Kaneki...",
  "session_id": null,
  "timestamp": "2024-10-31T10:30:00Z",
  "processing_time_ms": 1250
}
```

##### 2. **Health Check** - `GET /health`
Check if the API is running:

```bash
curl http://localhost:8000/health
```

##### 3. **List Experts** - `GET /experts`
Get available experts:

```bash
curl http://localhost:8000/experts
```

##### 4. **API Documentation** - `GET /docs`
Interactive API documentation available at `http://localhost:8000/docs`

#### API Testing

Use the included test client:

```bash
python test_api.py
```

#### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build Docker image manually
docker build -t db2l-ai-agent .
docker run -p 8000:8000 db2l-ai-agent
```

---

## 🛠️ Technical Details

### Agent Type

Uses **ZERO_SHOT_REACT_DESCRIPTION** agent:
- **Zero-shot**: Works without task-specific training
- **ReAct**: Reasoning + Acting pattern (thinks before using tools)
- **Description**: Uses tool descriptions to decide which tool to call

### RAG Implementation

1. **Document Loading**: `TextLoader` reads the knowledge base
2. **Chunking**: `CharacterTextSplitter` splits on `---` separator
3. **Embedding**: `OllamaEmbeddings` creates vector representations
4. **Indexing**: `FAISS` stores vectors for fast retrieval
5. **Retrieval**: Semantic similarity search finds relevant experts
6. **Generation**: LLM synthesizes final answer with context

### Performance Considerations

- **First Run**: Slower (loads model, creates embeddings)
- **Subsequent Queries**: Fast (embeddings cached in memory)
- **Vector Store**: Lightweight (4 documents in demo)
- **Model**: llama3 ~4GB RAM required

---

## 🐛 Troubleshooting

### Common Issues

**1. "ModuleNotFoundError: No module named 'langchain'"**
```bash
# Make sure virtual environment is activated
source .venv/bin/activate
pip install -r requirements.txt
```

**2. "Connection refused" to Ollama**
```bash
# Start Ollama service
ollama serve

# Verify it's running
curl http://localhost:11434
```

**3. "Model 'llama3' not found"**
```bash
ollama pull llama3
```

**4. Deprecation Warnings**
```
# These are non-critical warnings about future LangChain versions
# The agent will still work. To suppress:
export PYTHONWARNINGS="ignore::DeprecationWarning"
```

---

## 🔮 Future Enhancements

- [ ] Add conversation memory (remember previous questions)
- [ ] Web interface (Streamlit/Gradio)
- [ ] Multi-language support
- [ ] Slack/Teams integration
- [ ] More sophisticated routing logic
- [ ] Analytics dashboard for support patterns
- [ ] Auto-update knowledge base from HR systems

---

## 📝 Dependencies

- `langchain` - Agent framework
- `langchain-community` - Community integrations (Ollama, FAISS)
- `langchain-classic` - Classic agent patterns
- `langchain-core` - Core LangChain abstractions
- `langchain-text-splitters` - Document chunking
- `faiss-cpu` - Vector similarity search
- `ollama` - Local LLM runtime

---

## 📄 License

MIT License - feel free to use and modify for your needs.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 👨‍💻 Author

**debug2live**
- GitHub: [@debug2live](https://github.com/debug2live)

---

## 🙏 Acknowledgments

- [LangChain](https://python.langchain.com/) for the amazing agent framework
- [Ollama](https://ollama.ai/) for local LLM capabilities
- [FAISS](https://faiss.ai/) for efficient vector search

---

**Happy Agent Building! 🚀**