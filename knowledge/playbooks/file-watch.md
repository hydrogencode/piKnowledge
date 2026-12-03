title: Run something when a file changes
keywords: dosya izle, file watch, inotify, klasör değişince, otomatik işlem
1. inotifywait -m -e close_write FOLDER (package inotify-tools) or the watchdog Python library.
2. Debounce repeated events.
3. Run as a service.
Pitfalls: loops when the action writes into the same folder.
