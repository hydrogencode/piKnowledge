title: Stop a frozen program
keywords: program dondu, kapanmıyor, kill
1. Try closing normally, then kill PID (TERM), and only then kill -9.
2. pkill -f NAME matches by command line; check with pgrep first.
Pitfalls: kill -9 losing unsaved data.
