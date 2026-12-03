title: Block repeated login attempts with Fail2ban
keywords: fail2ban kurulumu, brute force engelleme, basarisiz giris takibi
1. Install Fail2ban and configure it to watch the relevant service's log file, like SSH.
2. Set a threshold for how many failed attempts trigger a temporary ban.
3. Check the ban list periodically to see which addresses have been blocked.
4. Whitelist your own trusted addresses to avoid accidentally banning yourself.
Pitfalls: forgetting to whitelist your own regularly used address can result in locking yourself out after a few mistyped password attempts.
