title: Avoid broken symlinks by understanding relative paths
keywords: sembolik link relative path, link bozulma tasima, symlink tasinirsa ne olur
1. Create a symlink with an absolute path if it needs to keep working after being moved.
2. Understand that a relative symlink is resolved against its own current location, not the original one.
3. Test a symlink after moving it or its target to confirm it still resolves correctly.
4. Use ls -l to see exactly what path a symlink points to when debugging a broken one.
Pitfalls: moving a relative symlink without its target silently breaks it, often without an obvious error until it's accessed.
