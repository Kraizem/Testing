"""
DentAI - FastAPI Backend Server
Provides REST API endpoints for the AI-powered dental assistant.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

from chain import get_response, clear_session

# Initialize FastAPI app
app = FastAPI(
    title="DentAI API",
    description="AI-powered dental assistant backend",
    version="1.0.0"
)

# CORS middleware - allows frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response Models
class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str
    session_id: Optional[str] = "default"


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str
    session_id: str


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    service: str


# API Endpoints
@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint - basic info."""
    return HealthResponse(status="online", service="DentAI API")


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint for monitoring."""
    return HealthResponse(status="healthy", service="DentAI API")


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - processes user messages and returns AI responses.
    
    Args:
        request: ChatRequest containing message and session_id
        
    Returns:
        ChatResponse with AI-generated response
    """
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        response = await get_response(
            message=request.message.strip(),
            session_id=request.session_id
        )
        return ChatResponse(
            response=response,
            session_id=request.session_id
        )
    except Exception as e:
        print(f"Chat error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to generate response. Please try again."
        )


@app.post("/api/clear-session")
async def clear_chat_session(session_id: str = "default"):
    """Clear conversation history for a session."""
    success = clear_session(session_id)
    return {"cleared": success, "session_id": session_id}


# Run server directly if executed as main
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8001,
        reload=True  # Auto-reload on code changes
    )
