title: Review only staged changes with git diff --staged
keywords: git diff staged, index degisikliklerini gorme, commit oncesi inceleme
1. Stage some changes with git add, leaving others unstaged.
2. Run git diff --staged to see exactly what will be included in the next commit.
3. Run plain git diff separately to see the unstaged changes not yet added.
4. Use this distinction to commit in smaller, more focused chunks.
Pitfalls: assuming git diff alone shows everything about to be committed is a common mistake once some changes have already been staged.
