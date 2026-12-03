title: Share a folder with Windows (Samba)
keywords: samba, windows paylaşım, file sharing, ağ klasörü, network folder, smb, paylaşılan klasör
1. Install with sudo apt install samba and add a share section in smb.conf with path, read only = no and valid users.
2. Create the Samba password for the user with sudo smbpasswd -a USER (the user types it).
3. Restart smbd and open the share from Windows as two backslashes, the Pi's name, then the share name.
4. Share one folder, not the whole home or root.
Pitfalls: file permissions on the folder blocking writes even when Samba allows them.
