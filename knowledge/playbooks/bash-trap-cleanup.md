title: Run cleanup code on exit with bash's trap
keywords: bash trap komutu, script temizlik kodu, sinyal yakalama, cikis islemi
1. Define a cleanup function that removes temporary files or releases resources.
2. Register it with trap cleanup_function EXIT near the top of the script.
3. The trapped function runs automatically whether the script finishes normally or is interrupted.
4. Trap specific signals like SIGINT separately if you need different behavior for each.
Pitfalls: a trap set after some cleanup-worthy resource was created won't cover failures that happened before it was registered.
