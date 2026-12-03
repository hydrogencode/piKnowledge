title: Find out why booting is slow
keywords: yavaş açılıyor, slow boot, boot time, açılış süresi, systemd-analyze, startup slow
1. Total time: systemd-analyze; slowest units: systemd-analyze blame | head -20.
2. Chain of waits: systemd-analyze critical-chain.
3. Common causes: network wait (NetworkManager-wait-online), failed mounts, slow SD cards.
4. Disable services the user does not need with sudo systemctl disable NAME, after checking what they do.
Pitfalls: disabling services the desktop or the agent needs.
