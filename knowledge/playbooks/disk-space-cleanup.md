title: Free disk space safely
keywords: disk dolu, disk full, yer aç, free space, temizlik, cleanup, no space left, büyük dosyalar
1. See what is full: df -h; biggest folders: sudo du -xh / --max-depth=2 2>/dev/null | sort -rh | head -20.
2. Safe cleanups: sudo apt clean, sudo apt autoremove, sudo journalctl --vacuum-size=200M, old files in ~/.cache.
3. Look for large leftovers from tasks (videos, downloads, frames folders) and ask before deleting user files.
4. Check for deleted files still held open: sudo lsof +L1 (restart that program to free the space).
Pitfalls: deleting files the user still needs; removing packages that autoremove lists without reading the list.
