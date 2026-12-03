title: Find which commit broke something
keywords: git bisect, hatayı bul commit
1. git bisect start, mark good and bad, test each step until it finds the commit.
Pitfalls: flaky tests confusing bisect.
