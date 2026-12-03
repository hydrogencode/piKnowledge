title: PATH problems
keywords: command not found, path, komut bulunamadı
1. echo $PATH; add folders in the shell profile; /usr/games and the user's local bin folder are often missing.
2. Services have a minimal PATH; use full paths there.
Pitfalls: working in terminal but not in services.
