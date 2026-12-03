title: File permissions and ownership
keywords: izin, permission, chmod, chown, sahiplik, owner, erişim reddedildi, permission denied, yetki, executable, çalıştırılabilir
1. Read permissions with ls -l: the owner, the group and rwx bits for owner, group and others.
2. Make a script executable with chmod +x FILE; make a file private with chmod 600 FILE.
3. Folders need x to be entered: use chmod 755 for shared folders and 700 for private ones.
4. Give files back to a user with sudo chown USER:USER FILE (add -R only for a folder the user owns completely).
5. Prefer fixing ownership over loosening permissions; never use chmod 777.
6. Check the result by running the command as the real user (sudo -u USER ...).
Pitfalls: chmod -R on system folders; files created by root in a user's home; scripts on FAT USB drives cannot be made executable.
