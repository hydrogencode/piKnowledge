title: Mount a disk at boot
keywords: diski otomatik bağla, fstab
1. Add a UUID line to fstab with nofail; test with sudo mount -a before rebooting.
Pitfalls: boot hanging without nofail.
