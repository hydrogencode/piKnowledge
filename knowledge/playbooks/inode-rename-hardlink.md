title: Understand why a hard link survives a rename
keywords: inode rename hardlink, dosya adi degisince baglanti, inode numarasi sabit
1. Recognize that a file's inode number identifies its actual data, separate from its name.
2. Understand that renaming a file only changes the name pointing at that inode, not the inode itself.
3. Confirm a hard link to the file keeps working correctly even after the original is renamed.
4. Use this understanding to explain unexpected behavior when a renamed file's hard link still updates together with it.
Pitfalls: this behavior is specific to hard links; a symbolic link pointing at the old name breaks if that name no longer exists after a rename.
