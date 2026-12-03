title: Shelve new files too with git stash --include-untracked
keywords: git stash untracked, yeni dosyalari da sakla, stash kullanimi, gecici degisiklik kaydetme
1. Run git stash --include-untracked to shelve both modified and brand-new files.
2. Use git stash list to see every stashed set of changes.
3. Apply a specific stash back with git stash pop or git stash apply.
4. Use git stash -u as a shorter alias for the same include-untracked behavior.
Pitfalls: a plain git stash leaves new untracked files in place, which can be surprising if you expected a fully clean working tree.
