title: Work with file paths using pathlib
keywords: pathlib kullanimi, python dosya yolu, path nesnesi, dosya islemleri
1. Import Path from pathlib and wrap a string path to get an object with useful methods.
2. Use the / operator to join path segments instead of string concatenation.
3. Call methods like exists, is_file and mkdir directly on the Path object.
4. Use glob or rglob to find files matching a pattern under a directory.
Pitfalls: some older libraries expect plain strings, so wrap a Path in str() if a function rejects it.
