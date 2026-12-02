source: 49d00160f299
title: Dateien sichern und alte Backups aufräumen
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. Kopieren Sie mit rsync -a --delete SOURCE/ DEST/ für eine Spiegelung oder erstellen Sie datierte Archive: tar czf backup-$(date +%F).tar.gz FOLDER.
2. Speichern Sie Backups auf einer anderen Festplatte oder einem anderen Computer; ein Backup auf derselben SD-Karte geht mit dieser verloren.
3. Entfernen Sie alte Archive nach Alter mit find DEST -name 'backup-*.tar.gz' -mtime +7 -delete (überprüfen Sie den find-Befehl zuerst ohne -delete).
4. Führen Sie es jede Nacht mit einem systemd-Timer aus (siehe Anleitung für geplante Aufgaben).
5. Testen Sie eine Wiederherstellung einmal: Entpacken Sie ein Archiv in einen temporären Ordner und vergleichen Sie einige Dateien.
Pitfalls: Ein fehlender Schrägstrich am Ende bei rsync kopiert den Ordner in sich selbst; Füllen der Festplatte; Sichern des Backup-Ordners in sich selbst.
