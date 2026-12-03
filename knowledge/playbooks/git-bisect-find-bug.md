title: Find the commit that broke something with git bisect
keywords: git bisect kullanimi, hatali commit bulma, binary search commit, regresyon bulma
1. Start with git bisect start, then mark a known good and a known bad commit.
2. Git checks out a commit in between; test it and mark it good or bad.
3. Repeat until git bisect narrows down to the exact commit that introduced the problem.
4. Run git bisect reset when done to return to the original branch.
Pitfalls: bisecting across commits that don't build or test cleanly gives unreliable results; skip those commits instead of marking them.
