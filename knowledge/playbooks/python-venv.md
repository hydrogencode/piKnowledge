title: Isolated Python packages with a venv
keywords: venv, virtualenv, sanal ortam, pip install, paket kur python, requirements.txt
1. Create: python3 -m venv env inside the project; packages go into env without touching the system.
2. Install with env/bin/pip install NAME and freeze with env/bin/pip freeze > requirements.txt.
3. Run with env/bin/python app.py (no need to activate in scripts or services).
4. To use system packages too (like picamera2), create it with --system-site-packages.
Pitfalls: pip install into the system Python is refused on Bookworm; venvs copied to another machine break.
