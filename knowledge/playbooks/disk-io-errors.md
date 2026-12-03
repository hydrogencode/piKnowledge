title: Input/output errors
keywords: input output error, giriş çıkış hatası, errno 5, i/o error, disk hatası
1. Stop writing; check dmesg for USB resets and voltage warnings.
2. Most often: weak power for the Pi plus a USB SSD; also bad adapters or cards.
3. Fix power, reboot, then check the disk; back up important data.
Pitfalls: continuing heavy work during errors.
