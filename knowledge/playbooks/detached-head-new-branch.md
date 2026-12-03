title: Avoid losing commits made in a detached HEAD state
keywords: detached head durumu, commit kaybi git, yeni branch olusturma kurtarma
1. Recognize a detached HEAD state when git mentions it after checking out a specific commit.
2. Avoid making new commits in this state unless you plan to immediately create a branch for them.
3. Run git checkout -b with a new branch name right away to anchor any new commits.
4. Use git log and git reflog to recover commits if you already made some before noticing the detached state.
Pitfalls: switching away from a detached HEAD without creating a branch first can leave those commits unreachable and eventually garbage collected.
