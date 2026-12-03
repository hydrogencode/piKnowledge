title: Understand the difference between hard links and symlinks
keywords: hard link sembolik link farki, dosya baglantisi, ln komutu kullanimi
1. A hard link points to the same underlying data as the original file, sharing the same inode.
2. A symbolic link is a separate small file that just stores a path to the target.
3. Deleting the original file breaks a symlink but leaves a hard link's data intact.
4. Hard links can't cross filesystem boundaries, while symlinks generally can.
Pitfalls: editing through a symlink to a moved or deleted target silently fails or creates a new unrelated file.
