title: Back up files and keep old backups tidy
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. Copy with rsync -a --delete SOURCE/ DEST/ for a mirror, or make dated archives: tar czf backup-$(date +%F).tar.gz FOLDER.
2. Store backups on another disk or another computer; a backup on the same SD card is lost with it.
3. Remove old archives by age with find DEST -name 'backup-*.tar.gz' -mtime +7 -delete (check the find command without -delete first).
4. Run it every night with a systemd timer (see the scheduled jobs guide).
5. Test a restore once: unpack one archive into a temporary folder and compare a few files.
Pitfalls: a missing trailing slash in rsync copies the folder inside itself; filling the disk; backing up the backup folder into itself.
