title: Resolve an mDNS hostname conflict between devices
keywords: mdns hostname catismasi, ayni isim iki cihaz, local isim cakismasi
1. Check whether two devices on the network are advertising the same local hostname.
2. Rename one of the conflicting devices to a unique hostname through its network settings.
3. Reboot or restart the relevant network service after renaming to let the new name propagate.
4. Confirm both devices are reachable by name again after the rename.
Pitfalls: some devices silently fall back to a slightly altered name on conflict, which can be confusing until you notice the change.
