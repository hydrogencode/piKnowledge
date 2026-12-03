title: Check configured remotes with git remote -v
keywords: git remote -v kullanimi, uzak depo adresleri, fetch push url gorme
1. Run git remote -v to list every configured remote along with its fetch and push URLs.
2. Confirm you're pointed at the expected repository before pushing anything important.
3. Add a new remote with git remote add if you need to push to an additional location.
4. Update an existing remote's URL with git remote set-url if it moved or changed.
Pitfalls: pushing without checking git remote -v first can send commits to the wrong fork or repository if multiple remotes are configured.
