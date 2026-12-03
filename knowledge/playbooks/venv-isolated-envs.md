title: Keep project dependencies isolated with venv
keywords: python venv, sanal ortam kurma, bagimlilik cakismasi onleme, proje ortami
1. Run python3 -m venv to create a new virtual environment folder for a project.
2. Activate it before installing packages, so pip installs into the isolated environment.
3. Freeze installed packages to a requirements file so the environment can be recreated elsewhere.
4. Deactivate the environment when switching to a different project.
Pitfalls: forgetting to activate the environment silently installs packages system-wide instead.
