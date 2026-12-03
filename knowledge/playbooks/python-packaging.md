title: Make a Python project installable
keywords: pyproject, packaging, pip install -e, paket yap, modül
1. Use a pyproject.toml with the project name, version and dependencies.
2. Put code in a package folder with __init__.py.
3. Install for development with pip install -e . in a venv.
4. Add a console script entry point for a command name.
Pitfalls: missing package data files.
