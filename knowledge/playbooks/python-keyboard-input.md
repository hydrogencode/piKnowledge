title: Read keys in terminal programs
keywords: tuş oku, klavye python, getch
1. curses for full-screen terminal apps; tty and termios for single keys.
2. In GUI apps use the toolkit's key events.
Pitfalls: terminal left broken after a crash (wrap with curses.wrapper).
