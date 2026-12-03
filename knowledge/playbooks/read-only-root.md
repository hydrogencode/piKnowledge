title: Protect the system with a read-only file system
keywords: salt okunur sistem, overlay file system, read only root, kiosk koruma
1. raspi-config Performance Options has the Overlay File System option.
2. Changes are lost at reboot while it is on; turn it off to update.
3. Good for kiosks that lose power often.
Pitfalls: forgetting it is on and losing changes.
