title: Which Python runs my script
keywords: python sürümü, python version, python3 hangisi, module not found wrong python
1. Check python3 --version and which python3; in scripts print sys.executable.
2. A venv has its own python; use env/bin/python explicitly.
3. Services may use a different PATH; use full paths.
Pitfalls: installing a module for one Python and running another.
