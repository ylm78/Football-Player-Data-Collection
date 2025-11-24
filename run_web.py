#!/usr/bin/env python
"""Script de démarrage pour l'interface web."""
import sys
from pathlib import Path

# Ajouter src au PYTHONPATH
project_root = Path(__file__).parent
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Importer et lancer l'application web
if __name__ == "__main__":
    import uvicorn
    from config.settings import settings

    uvicorn.run(
        "src.web.app:app",
        host=settings.web_host,
        port=settings.web_port,
        reload=settings.debug,
    )

