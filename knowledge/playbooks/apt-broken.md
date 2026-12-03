title: Fix broken packages
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. Run sudo dpkg --configure -a, then sudo apt-get -f install.
2. Read the exact package names in the error; held or conflicting packages show there.
3. Free disk space if writes fail.
4. Avoid mixing packages from other distributions.
Pitfalls: adding Ubuntu PPAs to Raspberry Pi OS.
