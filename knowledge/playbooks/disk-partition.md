title: Partition and format a disk
keywords: disk biçimlendir, format disk, partition, bölüm, mkfs, fdisk, parted, yeni disk, new disk, usb disk format
1. Identify the disk with lsblk -f; be absolutely sure of the device name (for example /dev/sda) and that it is not the system disk.
2. Ask the user to confirm before erasing: formatting destroys all data on that disk.
3. Create a partition table and one partition: sudo parted /dev/sdX --script mklabel gpt mkpart primary ext4 0% 100%.
4. Format the new partition with the ext4 maker tool for Linux use, or exFAT (package exfatprogs) for sharing with Windows, after the user confirmed.
5. Mount it and check free space with df -h.
Pitfalls: picking the wrong device (the SD card or SSD the system runs from); formatting without the user's clear consent.
