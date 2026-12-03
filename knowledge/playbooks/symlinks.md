title: Links to files and folders
keywords: symlink, kısayol, link, ln -s, sembolik bağ, shortcut, bağlantı
1. Create a symbolic link: ln -s TARGET LINKNAME (target first).
2. Use absolute paths for targets so the link works from anywhere.
3. See where a link points: ls -l LINK or readlink -f LINK.
4. Remove the link with rm LINK (no trailing slash), which does not touch the target.
5. For a desktop shortcut that starts a program, use a .desktop file instead.
Pitfalls: recursive deletion through a link to a folder with a trailing slash deletes the target's contents.
