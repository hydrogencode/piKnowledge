title: Filter commit history by author with git log
keywords: git log author kullanimi, yazara gore filtreleme, katkici gecmisi
1. Run git log --author followed by a name or email pattern to match.
2. Review only the commits made by that specific person across the project's history.
3. Combine with other git log flags like --oneline for a more compact view.
4. Use this to review a specific contributor's work during a code review or audit.
Pitfalls: the author filter matches against the commit's recorded author field, which can differ from who actually wrote the code if commits were later rebased or amended by someone else.
