title: Run commands from Python safely
keywords: python komut çalıştır, subprocess run
1. Pass the command as a list of arguments with a timeout and captured output; that avoids shell injection.
2. Check returncode and show stderr on failure.
Pitfalls: shell=True with user input.
