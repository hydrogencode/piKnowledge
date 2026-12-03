title: Find and change text with regular expressions
keywords: regex, düzenli ifade, metin bul, find replace, sed, grep, text processing
1. Search with grep -E 'pattern' files (-r for folders, -n for line numbers).
2. Replace in place with sed -i 's/old/new/g' file after a backup or a test without -i.
3. In Python use re with raw strings.
4. Test patterns on a few lines first.
Pitfalls: greedy patterns matching too much; sed -i without a backup.
