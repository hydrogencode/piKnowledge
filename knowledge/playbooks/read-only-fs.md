title: File system became read-only
keywords: read-only file system, salt okunur, yazılamıyor, disk kilitlendi
1. The kernel remounts read-only after disk errors; check dmesg.
2. Usually power or a failing card or adapter; fix power first.
3. Back up data, then run fsck from another system and replace the card if errors repeat.
Pitfalls: continuing to write to a failing disk.
