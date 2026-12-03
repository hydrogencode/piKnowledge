title: Diagnose a crashed service using its exit code
keywords: servis exit code anlami, journalctl hata kodu, crash sebebini bulma
1. Check journalctl for the service to find the exit code reported when it stopped.
2. Look up what that specific exit code commonly indicates, such as a segmentation fault or a config error.
3. Combine the exit code with the surrounding log lines for more specific clues.
4. Fix the underlying cause rather than just adding an automatic restart that papers over the crash.
Pitfalls: a generic exit code without reading the surrounding log context often doesn't explain enough on its own.
