title: SSH client shortcuts and file copy
keywords: ssh config, ssh kısayol, scp, rsync over ssh, sftp, uzak dosya kopyala, remote copy
1. Add a host shortcut in the user's ssh client config file (Host pi, HostName ADDRESS, User USER); then ssh pi works.
2. Copy files: scp FILE pi:~/ or rsync -avP FOLDER/ pi:~/FOLDER/ (resumable, shows progress).
3. Run one remote command: ssh pi 'df -h'.
4. Keep connections alive with ServerAliveInterval 30 in the config.
Pitfalls: rsync trailing slash meaning; copying over a slow link without -z.
