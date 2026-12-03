title: Keep an SSD fast with TRIM
keywords: trim, ssd hızı, fstrim
1. Enable fstrim.timer; check support with lsblk --discard.
2. Some USB adapters need extra settings for TRIM.
Pitfalls: adapter not passing TRIM.
