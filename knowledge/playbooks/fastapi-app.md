title: Build an API with FastAPI
keywords: fastapi, uvicorn, python api, async api, swagger
1. Install fastapi and uvicorn in a venv; define endpoints with type hints.
2. Run with uvicorn app:app --host localhost --port 8000 and put nginx in front for network access.
3. The automatic docs are at /docs; useful for testing.
4. Use a systemd service for production.
Pitfalls: running with --reload in production.
