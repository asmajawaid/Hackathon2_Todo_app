"""Main FastAPI Application for Todo Backend."""

from fastapi import FastAPI
from .api.routes import tasks

app = FastAPI(
    title="Todo Backend API",
    description="REST API for Todo application with JWT authentication",
    version="1.0.0"
)

# Include API routes
app.include_router(tasks.router, prefix="/api", tags=["tasks"])

@app.get("/")
def read_root():
    """Root endpoint for health check."""
    return {"message": "Todo Backend API is running"}

@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}