title: Update file timestamps without changing content using touch
keywords: touch komutu kullanimi, zaman damgasi guncelleme, bos dosya olusturma
1. Run touch on an existing file to update its modification timestamp to the current time.
2. Run touch on a filename that doesn't exist yet to create an empty file with that name.
3. Use the -d flag to set a specific timestamp instead of the current time.
4. Use touch in scripts that need to mark a file as recently updated without modifying its contents.
Pitfalls: touching a file used as a build timestamp marker without actually changing its content can confuse build tools that rely on real content changes.
