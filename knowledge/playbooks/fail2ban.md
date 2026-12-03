title: Block repeated login attempts with fail2ban
keywords: fail2ban, brute force, saldırı, ssh attack, ban ip, giriş denemesi, güvenlik
1. Install with sudo apt install fail2ban; it protects SSH out of the box.
2. Put settings in a local override file next to the main jail file (never edit the main one): bantime, findtime, maxretry.
3. On Bookworm set backend = systemd for sshd because logs are in the journal.
4. Restart with sudo systemctl restart fail2ban and check with sudo fail2ban-client status sshd.
5. Unban an address with sudo fail2ban-client set sshd unbanip ADDRESS.
Pitfalls: no log file to read on journal-only systems (use the systemd backend); banning your own address while testing.
