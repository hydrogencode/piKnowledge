title: Find large folders quickly with du
keywords: du komutu disk kullanimi, buyuk klasor bulma, disk alani analizi
1. Run du -h --max-depth=1 on a directory to see the size of each immediate subfolder.
2. Increase max-depth gradually to drill into whichever folder is using the most space.
3. Sort the output with sort -h to see the largest folders at a glance.
4. Combine with df to compare how much of the total disk the largest folders actually represent.
Pitfalls: du reports allocated disk space, which can differ slightly from apparent file size on filesystems using compression or sparse files.
