title: Keep programs running after disconnect with tmux
keywords: tmux, screen, ssh kopunca, keep running, oturum, session, background terminal, arka planda
1. Install with sudo apt install tmux; start a named session: tmux new -s work.
2. Detach with Ctrl+b then d; the program keeps running.
3. Reattach later with tmux attach -t work; list sessions with tmux ls.
4. For a program that must survive reboots, use a systemd service instead.
5. The agent can start a detached session directly: tmux new -d -s job 'command > log.txt 2>&1'.
Pitfalls: forgetting that sessions end at reboot; nested tmux key confusion.
