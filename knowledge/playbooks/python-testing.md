title: Test Python code with pytest
keywords: test, pytest, unit test, birim testi, test yaz, unittest
1. Install pytest (apt python3-pytest or venv).
2. Write test_ functions with plain assert statements in test_*.py files.
3. Run pytest -q; fix the first failure first.
4. Use tmp_path for files and mock network calls.
Pitfalls: tests that depend on the internet or the clock.
