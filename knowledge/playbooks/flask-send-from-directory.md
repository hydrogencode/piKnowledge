title: Serve files safely in Flask with send_from_directory
keywords: flask dosya servisi, send_from_directory, guvenli dosya indirme, path traversal onleme
1. Import send_from_directory from flask and call it with the base folder and requested filename.
2. Let Flask validate the filename internally rather than building the path manually with string concatenation.
3. Set as_attachment=True if the file should download instead of displaying in the browser.
4. Restrict the base folder to only the files meant to be public.
Pitfalls: building the file path yourself with user input opens a path traversal vulnerability; always use send_from_directory.
