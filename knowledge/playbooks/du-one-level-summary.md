title: Get a quick one-level size summary with du -sh
keywords: du sh ozet, tek seviye klasor boyutu, hizli disk kontrolu
1. Run du -sh * inside a directory to see a summarized size for each immediate item.
2. Sort the output manually or pipe through sort -h for a ranked view.
3. Use this as a fast first check before drilling deeper with a full recursive du.
4. Combine with df -h to see how much of the total disk those folders represent.
Pitfalls: du -sh * only looks at visible files; hidden dotfiles need a separate check with du -sh .[!.]* or similar.
