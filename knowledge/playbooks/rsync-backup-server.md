title: Back up to another computer over the network
keywords: ağ yedeği, network backup, rsync ssh, uzak yedek, nas backup
1. Set up SSH key login to the backup machine.
2. Run rsync -a --delete SRC/ USER@HOST:BACKUPDIR/ from a systemd timer.
3. Keep several dated copies (hard links with --link-dest) so mistakes can be undone.
4. Check the log after each run.
Pitfalls: --delete mirroring an accidental deletion; no old versions.
