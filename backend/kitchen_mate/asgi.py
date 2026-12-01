"""Opt-in ASGI entry point that preserves Earnalism's source-bound server.py."""
import os

try:
    from backend.server import app, client
    from backend.kitchen_mate.api import build_router
except ModuleNotFoundError as exc:
    if exc.name != 'backend':
        raise
    from server import app, client
    from kitchen_mate.api import build_router

if os.environ.get('KITCHEN_MATE_ENABLED', '').lower() == 'true':
    app.include_router(build_router(client))
