title: Automatic security updates
keywords: otomatik güncelleme, automatic updates, unattended-upgrades, security updates, güvenlik güncellemesi
1. Install with sudo apt install unattended-upgrades and enable with sudo dpkg-reconfigure -plow unattended-upgrades.
2. It installs security updates daily; settings live in /etc/apt/apt.conf.d/50unattended-upgrades.
3. Check what it did in /var/log/unattended-upgrades/.
4. Automatic reboots are off by default; turn them on only if the user agrees.
Pitfalls: the agent's own apt commands wait for the lock while it runs.
