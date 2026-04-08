"""Application configuration and initialization."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.utils.constants import API_TITLE, API_VERSION, API_DESCRIPTION


def create_app() -> FastAPI:
    """
    Factory function to create and configure the FastAPI application.
    
    Returns:
        FastAPI: Configured application instance with middleware and settings.
    """
    app = FastAPI(
        title=API_TITLE,
        description=API_DESCRIPTION,
        version=API_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json"
    )
    
    # Apply CORS middleware for cross-origin requests
    apply_cors_middleware(app)
    
    return app


def apply_cors_middleware(app: FastAPI) -> None:
    """
    Configure CORS middleware to allow all origins, methods, and headers.
    
    In production, restrict origins to authorized domains only.
    
    Args:
        app: FastAPI application instance.
    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # TODO: Restrict in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
