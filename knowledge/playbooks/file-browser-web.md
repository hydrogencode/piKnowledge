title: Browse and share files in a web page
keywords: dosya yöneticisi web, web file manager, filebrowser, dosya paylaş web, upload page
1. A simple read-only share: python3 -m http.server 8000 in the folder (local network only, no password).
2. For uploads and accounts use a file manager app such as File Browser (official ARM binary or container) with a strong password.
3. Limit it to one folder.
4. Do not expose it to the internet without HTTPS and authentication.
Pitfalls: sharing the whole home folder.
