title: Mark release points with git tags
keywords: git tag kullanimi, surum isaretleme, release noktasi git, etiketleme commit
1. Run git tag followed by a tag name on the commit you want to mark as a release.
2. Use an annotated tag with -a and a message for releases that need more context.
3. Push tags explicitly with git push --tags, since they aren't pushed automatically with commits.
4. Check out a specific tag later to see the exact state of the project at that release.
Pitfalls: forgetting --tags on push leaves tags only in your local repository, invisible to anyone else who clones it.
