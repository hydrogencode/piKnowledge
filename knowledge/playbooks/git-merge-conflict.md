title: Resolve git merge conflicts
keywords: merge conflict, çakışma, git conflict, rebase conflict, birleştirme hatası
1. See conflicted files with git status.
2. Open each file, choose the right lines between the conflict markers and remove the markers.
3. Mark resolved with git add FILE, then git commit (or git rebase --continue).
4. If it gets confusing, git merge --abort or git rebase --abort returns to the start.
Pitfalls: committing files that still contain markers.
