title: Edit files safely with sed -i and a backup
keywords: sed -i kullanimi, dosya yerinde duzenleme, yedek alarak sed
1. Run sed with -i and a backup suffix, like -i.bak, so the original is preserved.
2. Apply your substitution pattern to the file as usual.
3. Compare the new file against the backup to confirm the change did what you expected.
4. Delete the backup once you're confident the edit was correct.
Pitfalls: running sed -i without a backup suffix on an untested pattern can corrupt a file with no easy way to recover the original content.
