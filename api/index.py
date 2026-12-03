# Vercel Python entry point: serves the existing Flask API (backend/python_api/app.py)
# at /api/* on the same domain as the frontend.
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend", "python_api"))

from app import app  # noqa: E402  (WSGI app picked up by Vercel)
