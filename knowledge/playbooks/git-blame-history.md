title: Find who changed a line with git blame
keywords: git blame kullanimi, satir degisikligi bulma, kod gecmisi inceleme
1. Run git blame on a file to see which commit last modified each line.
2. Use the commit hash shown to look up the full commit message and context.
3. Combine with git log -p on that commit to see the full change, not just the final line.
4. Use git blame -L to limit output to a specific line range in a large file.
Pitfalls: a line reformatted without changing its meaning shows the reformatting commit, not the one that originally wrote the logic.
