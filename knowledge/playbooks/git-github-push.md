title: Publish a project on GitHub
keywords: github, push, repo oluştur, yayınla github, git push, gh
1. The user creates the repository or gives a token with limited rights; store it with git credential helper or gh auth login (the user logs in).
2. Add a README and a .gitignore; check that no secrets are staged.
3. git remote add origin URL, then git push -u origin main.
4. Never put the token into the remote URL or scripts.
Pitfalls: pushing secrets; tokens in shell history.
