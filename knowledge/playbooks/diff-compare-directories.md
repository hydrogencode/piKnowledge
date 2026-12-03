title: Compare two directories quickly with diff
keywords: diff dizin karsilastirma, klasor farki bulma, dosya eksik tespiti
1. Run diff -rq on two directory paths to list which files differ or exist in only one.
2. Use plain diff -r without -q if you also want to see the actual content differences.
3. Narrow comparisons with --exclude to skip files that are expected to differ, like logs.
4. Use this before trusting a backup folder to actually match the original.
Pitfalls: diff -rq only reports that files differ, not how, so switch to a full diff when you need the actual content changes.
