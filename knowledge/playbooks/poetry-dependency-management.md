title: Manage Python dependencies and packaging with Poetry
keywords: poetry kullanimi, bagimlilik yonetimi python, paketleme konfigurasyonu
1. Install Poetry and run its init command to create a pyproject.toml for the project.
2. Add dependencies with poetry add, which updates both the config and a lock file.
3. Use poetry install to recreate the exact locked environment on another machine.
4. Use poetry build and poetry publish when the project is ready to be packaged and shared.
Pitfalls: mixing poetry-managed dependencies with manual pip installs in the same environment can cause confusing version conflicts.
