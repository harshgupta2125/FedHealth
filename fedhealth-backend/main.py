"""
FedHealth Enterprise API - Entry Point
=====================================
Fast, private, secure real-time ICU monitoring platform.

A production-grade backend gateway for distributed IoT health sensors and
federated machine learning model orchestration. Implements industry-standard
SDLC principles: clear separation of concerns, modular architecture,
comprehensive type hints, and extensible design patterns.
"""

from app.core.config import create_app
from app.routes import telemetry, nodes, federated_learning

# ============================================================================
# APPLICATION FACTORY
# ============================================================================
# Create and configure the FastAPI application instance
app = create_app()

# ============================================================================
# ROUTE REGISTRATION
# ============================================================================
# Register domain-specific route handlers following API contract design
app.include_router(telemetry.router)
app.include_router(nodes.router)
app.include_router(federated_learning.router)


# ============================================================================
# HEALTH CHECK ENDPOINT
# ============================================================================
@app.get("/health", tags=["System"])
def health_check() -> dict:
    """
    Kubernetes liveness probe endpoint.
    
    Returns:
        dict: Service health status.
    """
    return {"status": "healthy", "service": "fedhealth-api"}


if __name__ == "__main__":
    import uvicorn
    
    # Development server with auto-reload
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )
