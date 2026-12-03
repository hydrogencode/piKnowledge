title: No space left on device
keywords: no space left, disk dolu, yer kalmadı
1. df -h to see which disk; du and ncdu to find big folders; clean apt cache, old logs, downloads.
2. Check inodes with df -i when space looks free.
Pitfalls: deleting needed files in a hurry.
