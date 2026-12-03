title: Mirror two disks (RAID 1)
keywords: raid, mdadm, disk aynalama, mirror, yedekli disk
1. mdadm --create with level 1 on two empty disks the user agreed to use.
2. Save the array config and update the initramfs so it assembles at boot.
3. RAID is not a backup; keep separate backups.
Pitfalls: USB disks dropping out of the array on weak power.
