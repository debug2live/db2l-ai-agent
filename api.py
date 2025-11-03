"""
FastAPI wrapper for DB2L AI Agent
Provides REST API endpoints to interact with the Technical Support Coordinator
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional
import uvicorn
import logging
from datetime import datetime

from agent.coordinator import create_agent_executor, clean_agent_response

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="DB2L AI Agent API",
    description="Technical Support Coordinator powered by LangChain and RAG",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure as needed for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global agent instance (initialized once)
agent_executor = None

# Pydantic models for request/response
class QueryRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    
    class Config:
        schema_extra = {
            "example": {
                "message": "My Kubernetes pod keeps crashing, help!",
                "session_id": "user-123"
            }
        }

class QueryResponse(BaseModel):
    response: str
    session_id: Optional[str] = None
    timestamp: str
    processing_time_ms: int
    
    class Config:
        schema_extra = {
            "example": {
                "response": "For Kubernetes-related problems, I recommend contacting Ken Kaneki...",
                "session_id": "user-123",
                "timestamp": "2024-10-31T10:30:00Z",
                "processing_time_ms": 1250
            }
        }

class HealthResponse(BaseModel):
    status: str
    message: str
    timestamp: str
    agent_ready: bool

class ErrorResponse(BaseModel):
    error: str
    detail: str
    timestamp: str

@app.on_event("startup")
async def startup_event():
    """Initialize the agent on startup"""
    global agent_executor
    try:
        logger.info("🚀 Starting DB2L AI Agent API...")
        logger.info("Initializing agent executor...")
        agent_executor = create_agent_executor()
        logger.info("✅ Agent executor initialized successfully!")
    except Exception as e:
        logger.error(f"❌ Failed to initialize agent: {str(e)}")
        raise

@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "DB2L AI Agent API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
        "query": "/query"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy" if agent_executor is not None else "unhealthy",
        message="DB2L AI Agent is running" if agent_executor is not None else "Agent not initialized",
        timestamp=datetime.utcnow().isoformat(),
        agent_ready=agent_executor is not None
    )

@app.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    """
    Send a query to the AI agent
    
    - **message**: The user's question or request
    - **session_id**: Optional session identifier for tracking
    """
    if agent_executor is None:
        raise HTTPException(
            status_code=503, 
            detail="Agent not initialized. Please check server logs."
        )
    
    start_time = datetime.utcnow()
    
    try:
        logger.info(f"Processing query: {request.message[:100]}...")
        
        # Query the agent
        response = agent_executor.invoke({
            "input": request.message
        })
        
        end_time = datetime.utcnow()
        processing_time = int((end_time - start_time).total_seconds() * 1000)
        
        # Extract the response text - handle different response formats
        if isinstance(response, dict):
            if 'output' in response:
                response_text = response['output']
            elif 'result' in response:
                response_text = response['result']
            else:
                # If response is a dict but doesn't have expected keys
                response_text = str(response)
        elif isinstance(response, str):
            response_text = response
        else:
            response_text = str(response)
        
        # Clean up the response to remove agent thinking process
        response_text = clean_agent_response(response_text)
        
        # Handle empty responses after cleaning
        if not response_text or response_text.strip() == "":
            response_text = "I apologize, but I couldn't generate a proper response. Please try rephrasing your question or contact support directly."
        
        logger.info(f"Query processed successfully in {processing_time}ms")
        
        return QueryResponse(
            response=response_text,
            session_id=request.session_id,
            timestamp=end_time.isoformat(),
            processing_time_ms=processing_time
        )
        
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )

@app.get("/experts")
async def list_experts():
    """
    Get information about available experts in the knowledge base
    """
    try:
        # This could be enhanced to parse the knowledge base and return structured data
        return {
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
    except Exception as e:
        logger.error(f"Error fetching experts: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics")
async def get_metrics():
    """
    Get basic API metrics (could be extended with proper monitoring)
    """
    return {
        "agent_status": "active" if agent_executor is not None else "inactive",
        "uptime": "Available in production version",
        "total_queries": "Available with database integration",
        "average_response_time": "Available with database integration"
    }

# Exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return {
        "error": exc.detail,
        "status_code": exc.status_code,
        "timestamp": datetime.utcnow().isoformat()
    }

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {str(exc)}")
    return {
        "error": "Internal server error",
        "detail": str(exc),
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    """
    Run the API server
    Usage: python api.py
    """
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Set to False in production
        log_level="info"
    )