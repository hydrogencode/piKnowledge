title: Resolve a git merge conflict's markers correctly
keywords: git merge conflict cozme, catisma isaretleri, merge marker duzenleme
1. Open the conflicted file and find the sections surrounded by conflict markers.
2. Compare the two versions shown between the markers to decide what the final content should be.
3. Edit the file to keep the correct content and remove all the marker lines completely.
4. Stage the resolved file and continue the merge or commit to finish resolving the conflict.
Pitfalls: leaving a stray conflict marker in the file by accident introduces a syntax error that's easy to miss in a quick review.
