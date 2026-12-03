title: Flexible disk space with LVM
keywords: lvm, mantıksal disk, logical volume, disk genişlet, volume group
1. Create a physical volume, a volume group and logical volumes with pvcreate, vgcreate and lvcreate (on a disk the user agreed to erase).
2. Grow a volume with lvextend -r to resize the file system too.
3. Check with lvs and df -h.
Pitfalls: using the system disk by mistake.
