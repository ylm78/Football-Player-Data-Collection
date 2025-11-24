"""FastAPI application main file."""

import sys
from pathlib import Path

# Setup path
project_root = Path(__file__).parent.parent.parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader
from loguru import logger

from config.settings import settings

# Initialize FastAPI app
app = FastAPI(
    title="Football Player Data Collection",
    description="API et interface web pour l'analyse des données footballistiques",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Mount static files
app.mount("/static", StaticFiles(directory="src/web/static"), name="static")

# Templates
jinja_env = Environment(loader=FileSystemLoader("src/web/templates"))


def render_template(template_name: str, request: Request, **kwargs):
    """Render a Jinja2 template."""
    template = jinja_env.get_template(template_name)
    return HTMLResponse(template.render(request=request, **kwargs))


@app.on_event("startup")
async def startup_event():
    """Initialize on startup."""
    # Import all models once to register them with SQLAlchemy
    # Use models_loader to ensure single import
    try:
        from src.database.models_loader import Player, Team, League, Match, Season  # noqa: F401
        logger.info("Models loaded successfully")
    except Exception as e:
        logger.warning(f"Could not load models: {e}")
    
    logger.info("Starting Football Data Collection Web Interface")
    logger.info(f"Environment: {settings.environment}")


@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Root endpoint - redirect to dashboard."""
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url="/dashboard")


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Dashboard page."""
    return render_template("dashboard.html", request)


@app.get("/standings", response_class=HTMLResponse)
async def standings(request: Request):
    """Standings page."""
    return render_template("standings.html", request)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "environment": settings.environment}


# Import and include routers
from src.web.api.routes import players, analytics, players_api

# Web pages routes
app.include_router(players.router, prefix="/players", tags=["players"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])

# API routes
app.include_router(players_api.router, prefix="/api/players", tags=["players-api"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics-api"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.web.app:app",
        host=settings.web_host,
        port=settings.web_port,
        reload=settings.debug,
    )

