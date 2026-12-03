title: Version control with git
keywords: git, versiyon kontrol, commit, branch, github, repo, depo
1. Start: git init, git add, git commit -m 'message'; set user.name and user.email first.
2. Check before committing: git status and git diff --staged.
3. Use branches for experiments: git switch -c NAME.
4. Pushing to GitHub needs the user's token or SSH key; the user provides it, never hard-code it.
5. Ignore build and secret files with .gitignore.
Pitfalls: committing secrets; force-pushing over other people's work.
