title: Make SSH safer
keywords: ssh güvenliği, ssh hardening, root login kapat, ssh port
1. Use key login; then turn off password login in sshd_config (test keys first).
2. PermitRootLogin no.
3. Allow SSH only from the local network or through a VPN.
4. Restart ssh and test in a new session before closing the old one.
Pitfalls: locking yourself out.
