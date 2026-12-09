"""Vercel entrypoint: serves the hosted G2B MCP server (see docs/deploy-vercel.md)."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
os.environ.setdefault("G2B_ARTIFACT_DIR", str(ROOT / "artifacts"))

from starlette.applications import Starlette  # noqa: E402
from starlette.routing import Mount  # noqa: E402

from g2b_mcp.remote import create_remote_app  # noqa: E402

# Vercel looks for an ASGI application named ``app``. The MCP app starts its own session manager
# lazily, so no lifespan events are required from the platform.
app = Starlette(routes=[Mount("/", app=create_remote_app())])
