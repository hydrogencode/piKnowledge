title: Keep line endings consistent with .gitattributes
keywords: gitattributes line ending, satir sonu tutarliligi, windows linux line ending farki
1. Create a .gitattributes file in the repository root.
2. Add a rule like * text=auto to let Git normalize line endings automatically.
3. Set specific rules for file types that must keep a particular line ending, such as shell scripts.
4. Commit the .gitattributes file so the rule applies consistently for every contributor.
Pitfalls: adding .gitattributes after a repository already has mixed line endings may require a one-time renormalization commit.
