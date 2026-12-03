title: Skip a large cache folder with du's exclude option
keywords: du exclude kullanimi, cache klasoru haric tutma, disk raporu sadelestirme
1. Run du with the --exclude option and a pattern matching the cache folder to skip.
2. Get a cleaner size report that reflects the content you actually care about.
3. Run a separate du call specifically on the excluded folder if you want to check its size too.
4. Adjust the exclude pattern if the cache folder's name or location changes later.
Pitfalls: a slightly wrong exclude pattern can silently skip more or less than intended, so verify the report's total against expectations.
