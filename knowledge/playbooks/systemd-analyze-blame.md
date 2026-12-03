title: Find slow boot steps with systemd-analyze blame
keywords: systemd analyze blame, yavas acilis, boot suresi olcme, hangi servis yavas
1. Run systemd-analyze blame to list units ranked by how long each took to initialize.
2. Investigate the slowest entries first, since they usually account for most of the delay.
3. Use systemd-analyze critical-chain to see which units blocked each other in sequence.
4. Disable or delay unnecessary services that aren't needed immediately at boot.
Pitfalls: a slow unit isn't always the real bottleneck if it's waiting on a network or device that boots slowly itself.
