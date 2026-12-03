title: Apply a single commit to another branch with cherry-pick
keywords: git cherry-pick kullanimi, tek commit tasima, baska dala commit uygulama
1. Switch to the branch where the commit should be applied.
2. Run git cherry-pick with the commit hash from the other branch.
3. Resolve any conflicts the same way as a normal merge conflict, then continue the cherry-pick.
4. Use this to bring a specific fix across branches without merging unrelated history.
Pitfalls: cherry-picking the same commit onto multiple branches can create confusing duplicate history if those branches later merge together.
