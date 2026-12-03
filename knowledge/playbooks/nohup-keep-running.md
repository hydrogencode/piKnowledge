title: Keep a process running after closing the terminal with nohup
keywords: nohup kullanimi, terminal kapaninca calismaya devam, arka plan surekli calisma
1. Prefix a command with nohup to prevent it from receiving a hangup signal when the terminal closes.
2. Redirect its output to a file, since nohup by default writes to nohup.out.
3. Add an ampersand after the command to also run it in the background immediately.
4. Use a proper systemd service instead of nohup for anything that needs to survive a reboot.
Pitfalls: nohup alone doesn't background a process; you still need the trailing & to free up the terminal.
