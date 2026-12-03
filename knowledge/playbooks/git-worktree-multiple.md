title: Work on two branches at once with git worktree
keywords: git worktree kullanimi, ayni depoda iki dal, paralel calisma branch
1. Run git worktree add with a new folder path and a branch name.
2. Git checks out that branch into the new folder while the main folder keeps its own branch.
3. Work in both folders independently without switching branches back and forth.
4. Remove a worktree with git worktree remove once it's no longer needed.
Pitfalls: deleting a worktree's folder directly without running the remove command can leave stale references in the repository.
