title: Check SD card or disk health
keywords: sd kart, sd card, disk sağlığı, disk health, smart, bozuk sektör, bad blocks, read only, salt okunur
1. Signs of a failing card: read-only remounts, I/O errors in dmesg, files that change back after reboot.
2. For SSDs and HDDs read SMART data: sudo apt install smartmontools, then sudo smartctl -a /dev/sda (USB adapters may need -d sat).
3. Run a file system check on an unmounted partition only: sudo fsck -f /dev/sdX1.
4. Back up important data first when a disk shows errors.
5. Many 'disk' problems on a Pi are power problems; check vcgencmd get_throttled too.
Pitfalls: running fsck on a mounted root file system; writing more data to a failing card.
