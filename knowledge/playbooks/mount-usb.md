title: Mount USB drives and make mounts permanent
keywords: usb bellek, usb drive, mount, bağla, takılı disk, fstab, otomatik bağla, automount, harici disk, external disk
1. Find the drive with lsblk -f (name, file system, label, UUID).
2. Mount by hand: sudo mkdir -p /mnt/usb && sudo mount /dev/sdX1 /mnt/usb; for FAT or exFAT add -o uid=USER,gid=USER so the user can write.
3. For a permanent mount add a line to /etc/fstab using UUID=...; add nofail so the Pi still boots without the drive.
4. Test fstab with sudo mount -a before rebooting; an error here means the line is wrong.
5. Unmount safely with sudo umount /mnt/usb before unplugging.
Pitfalls: fstab without nofail can stop the boot; device names like sda change, UUIDs do not.
