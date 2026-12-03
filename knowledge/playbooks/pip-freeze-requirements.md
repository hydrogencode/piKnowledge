title: Share a reproducible environment with pip freeze
keywords: pip freeze requirements, bagimlilik dosyasi olusturma, ortam paylasimi python
1. Activate the project's virtual environment before running pip freeze.
2. Redirect the output to a requirements.txt file to capture every installed package and version.
3. Share the file so others can run pip install -r requirements.txt to match the environment.
4. Regenerate the file whenever dependencies change to keep it accurate.
Pitfalls: freezing without a virtual environment active captures every globally installed package, not just the project's own.
