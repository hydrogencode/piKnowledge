source: f536cee239e2
title: Join audio files
keywords: ses birleştir, mp3 birleştir, audio concat
1. List files in a text file and use -f concat -safe 0 -i list.txt -c copy when formats match.
2. Re-encode when sample rates differ.
Pitfalls: different formats with copy.
