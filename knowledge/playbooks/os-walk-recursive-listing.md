title: List files recursively with Python's os.walk
keywords: os walk kullanimi, python klasor gezme, recursive dosya listesi
1. Call os.walk with a starting directory to get a generator of folders, subfolders and files.
2. Unpack each yielded tuple into the current directory path, its subdirectories and its files.
3. Build full file paths by joining the directory path with each filename.
4. Use os.walk instead of manual recursion for simple directory tree traversal tasks.
Pitfalls: os.walk follows symlinked directories by default unless explicitly told not to, which can cause infinite loops on circular links.
