title: Sync folders between devices with Syncthing
keywords: syncthing, senkronize, sync folder, dosya eşitle, telefon pc eşitle
1. Install syncthing from Debian packages and run it as the user (systemctl --user enable --now syncthing or the system unit with @USER).
2. Open its web interface on localhost port 8384 and add devices by ID.
3. Share a folder and accept it on the other device.
4. Set a GUI password if the interface is reachable from the network.
Pitfalls: running it as root; syncing huge folders onto a small SD card.
