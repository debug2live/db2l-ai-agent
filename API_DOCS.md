# DB2L AI Agent API Documentation

## Overview

The DB2L AI Agent provides a RESTful API interface for interacting with the Technical Support Coordinator. The API is built using FastAPI and provides endpoints for querying the agent, checking health status, and retrieving expert information.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, no authentication is required. In production, consider implementing:
- API key authentication
- JWT tokens
- Rate limiting

## Endpoints

### 1. Root Endpoint

**GET** `/`

Returns basic API information.

**Response:**
```json
{
  "message": "DB2L AI Agent API",
  "version": "1.0.0",
  "docs": "/docs",
  "health": "/health",
  "query": "/query"
}
```

### 2. Health Check

**GET** `/health`

Check the health status of the API and agent.

**Response:**
```json
{
  "status": "healthy",
  "message": "DB2L AI Agent is running",
  "timestamp": "2024-10-31T10:30:00Z",
  "agent_ready": true
}
```

### 3. Query Agent

**POST** `/query`

Send a question to the AI agent.

**Request Body:**
```json
{
  "message": "string",
  "session_id": "string (optional)"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{
       "message": "My Kubernetes pod keeps crashing, help!",
       "session_id": "user-123"
     }'
```

**Response:**
```json
{
  "response": "For Kubernetes-related problems, I recommend contacting Ken Kaneki. He is a DevOps Specialist (Cloud-Native) with expertise in Kubernetes (K8s), Docker, GitLab CI, ArgoCD, and GitOps. Ken manages our K8s cluster and can help with pod errors, scaling, and deployments.",
  "session_id": "user-123",
  "timestamp": "2024-10-31T10:30:00Z",
  "processing_time_ms": 1250
}
```

### 4. List Experts

**GET** `/experts`

Get information about available experts in the knowledge base.

**Response:**
```json
{
  "experts": [
    {
      "name": "Tony Stark",
      "role": "Cloud Infrastructure Architect",
      "specialties": ["AWS", "Azure", "Terraform", "Cloud Architecture"]
    },
    {
      "name": "Tom Riddle", 
      "role": "Senior DevOps Engineer (On-Premise)",
      "specialties": ["Jenkins", "VMware", "Bash", "PowerShell", "Ansible"]
    },
    {
      "name": "Ken Kaneki",
      "role": "DevOps Specialist (Cloud-Native)", 
      "specialties": ["Kubernetes", "Docker", "GitLab CI", "ArgoCD", "GitOps"]
    },
    {
      "name": "Jenny Wakeman",
      "role": "Software Engineer (Backend)",
      "specialties": ["Python", "FastAPI", "Django", "PostgreSQL"]
    }
  ]
}
```

### 5. API Metrics

**GET** `/metrics`

Get basic API metrics (placeholder for production monitoring).

**Response:**
```json
{
  "agent_status": "active",
  "uptime": "Available in production version",
  "total_queries": "Available with database integration",
  "average_response_time": "Available with database integration"
}
```

## Error Handling

The API uses standard HTTP status codes:

- `200` - Success
- `400` - Bad Request
- `500` - Internal Server Error
- `503` - Service Unavailable (when agent is not initialized)

**Error Response Format:**
```json
{
  "error": "Error message",
  "detail": "Detailed error description",
  "timestamp": "2024-10-31T10:30:00Z"
}
```

## Interactive Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Example Usage

### Python Client

```python
import requests

# Query the agent
response = requests.post(
    "http://localhost:8000/query",
    json={"message": "Help with Jenkins pipeline failure"}
)

if response.status_code == 200:
    data = response.json()
    print(f"Agent Response: {data['response']}")
    print(f"Processing Time: {data['processing_time_ms']}ms")
else:
    print(f"Error: {response.status_code}")
```

### JavaScript/Node.js

```javascript
const response = await fetch('http://localhost:8000/query', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    message: 'Help with Jenkins pipeline failure',
    session_id: 'user-456'
  })
});

const data = await response.json();
console.log('Agent Response:', data.response);
```

### cURL

```bash
# Simple query
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"message": "Python API performance issue"}'

# Health check
curl http://localhost:8000/health

# List experts
curl http://localhost:8000/experts
```

## Production Considerations

### Security
- Add authentication middleware
- Implement rate limiting
- Use HTTPS
- Validate and sanitize inputs
- Add CORS configuration for specific domains

### Performance
- Add caching for frequent queries
- Implement connection pooling
- Use async/await for I/O operations
- Monitor response times

### Monitoring
- Add structured logging
- Implement metrics collection
- Set up health checks
- Use database for session tracking

### Deployment
- Use environment variables for configuration
- Set up proper error handling
- Configure load balancing
- Use container orchestration (Kubernetes)

## Environment Variables

```bash
# Optional environment variables
export OLLAMA_HOST=localhost:11434
export AGENT_MODEL=llama3
export API_HOST=0.0.0.0
export API_PORT=8000
export LOG_LEVEL=info
```