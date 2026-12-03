title: Repair a file system
keywords: dosya sistemi onar, fsck, disk hatası
1. Unmount first, then fsck -f the partition; for the root file system, run at boot or from another system.
Pitfalls: running fsck on a mounted disk.
