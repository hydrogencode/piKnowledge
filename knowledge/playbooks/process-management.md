title: Find and control running programs
keywords: process, işlem, program kapat, kill, durdur, stop program, çalışan programlar, ps, top, htop, cpu kullanımı
1. List what uses the most CPU or memory: ps aux --sort=-%cpu | head, or htop for a live view.
2. Find a program: pgrep -af NAME.
3. Ask it to stop: kill PID (sends TERM); only if it ignores that after some seconds use kill -9 PID.
4. Stop all by name with pkill -f '[N]AME' (the bracket avoids matching your own shell).
5. For services use systemctl stop NAME instead of killing them, or they restart.
Pitfalls: killing a service that systemd restarts at once; kill -9 losing unsaved data; killing the agent itself.
