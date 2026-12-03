title: Understand the difference between apt update and apt upgrade
keywords: apt update upgrade farki, paket listesi yenileme, paket yukseltme, apt temelleri
1. apt update refreshes the local list of available package versions from the repositories.
2. apt upgrade then installs newer versions of packages already on the system.
3. Run update before upgrade, since upgrade uses whatever list was last downloaded.
4. apt full-upgrade additionally allows removing packages if that's needed to resolve an upgrade.
Pitfalls: running upgrade without a recent update can install outdated versions or miss new releases entirely.
