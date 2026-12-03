title: Take encrypted deduplicated backups with Restic
keywords: restic yedekleme, sifreli yedek, backup script, deduplicated backup, snapshot yedek
1. Initialize a Restic repository on the target storage with a strong repository password.
2. Run restic backup against the folders you want to protect to create the first snapshot.
3. Schedule regular backups with a cron job or systemd timer.
4. Apply a retention policy with restic forget and prune to remove old snapshots automatically.
Pitfalls: losing the repository password makes every snapshot permanently unreadable.
