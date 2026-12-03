title: Clone a repository faster with a shallow clone
keywords: git shallow clone, depth 1 klonlama, hizli git clone, tam gecmis olmadan klon
1. Run git clone with --depth 1 to fetch only the latest commit instead of the full history.
2. Use this when you only need the current state of the project, not its history.
3. Deepen a shallow clone later with git fetch --unshallow if full history becomes necessary.
4. Avoid shallow clones when you plan to make commits that need a complete history for operations like bisect.
Pitfalls: some git operations, like certain rebases or bisects, behave unexpectedly or fail on a shallow clone's incomplete history.
