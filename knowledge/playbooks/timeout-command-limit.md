title: Prevent a hung command with the timeout utility
keywords: timeout komutu kullanimi, asilip kalan komut durdurma, sure siniri script
1. Prefix a command with timeout followed by a duration and the command itself.
2. The command is automatically killed if it hasn't finished within that duration.
3. Check the exit code afterward to distinguish a timeout from a normal failure.
4. Use this in scripts that call external tools which might occasionally hang unexpectedly.
Pitfalls: a command that spawns child processes may leave some of them running even after timeout kills the main process, unless handled carefully.
