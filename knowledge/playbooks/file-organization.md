title: Organize, find and clean up files
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. Look before changing: list what is there (ls -la, find DIR -maxdepth 2, du -sh *) and show the plan for many changes.
2. Move into folders by type or date with a short script; print what it will do first (dry run), then do it.
3. Never delete the user's files without being asked; move doubtful files into a folder named to-delete instead.
4. Find duplicates by checksum (sha256sum) rather than by name.
5. Rename in bulk carefully: keep extensions, avoid overwriting (mv -n).
6. Summarize what changed (counts and folders) at the end.
Pitfalls: spaces in file names; hidden files; overwriting files with the same name.
