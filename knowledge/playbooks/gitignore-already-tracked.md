title: Untrack files that were already committed before adding .gitignore
keywords: gitignore eski dosyalari gormuyor, zaten takip edilen dosya, rm cached kullanimi
1. Add the pattern to .gitignore as usual for future files.
2. Realize that already-tracked files matching the new pattern aren't automatically ignored.
3. Remove them from tracking explicitly, keeping the files on disk but no longer committed.
4. Commit that removal so the files stop showing up as tracked changes going forward.
Pitfalls: assuming a new .gitignore entry retroactively hides an already-tracked file is a very common and confusing mistake.
