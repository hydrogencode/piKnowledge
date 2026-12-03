title: Understand why du and df report different numbers
keywords: du df farki, disk kullanim raporu tutarsizligi, dosya boyutu filesystem boyutu
1. du reports space used by actual files it can see and walk through.
2. df reports space used at the whole filesystem level, including space held by deleted but still-open files.
3. A large gap between the two often means a process is still holding a deleted file open.
4. Use lsof to find which process holds a deleted file open if df and du disagree significantly.
Pitfalls: restarting the process holding a deleted file open is often the only way to actually reclaim the space df reports as used.
