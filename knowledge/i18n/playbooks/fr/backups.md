source: 49d00160f299
title: Sauvegarder les fichiers et organiser les anciennes sauvegardes
keywords: yedek, yedekle, backup, back up, arşiv, archive, kopyala, sync, rsync, eski yedekleri sil, restore, geri yükle
1. Copiez avec rsync -a --delete SOURCE/ DEST/ pour un miroir, ou créez des archives datées : tar czf backup-$(date +%F).tar.gz FOLDER.
2. Stockez les sauvegardes sur un autre disque ou un autre ordinateur ; une sauvegarde sur la même carte SD est perdue avec elle.
3. Supprimez les anciennes archives par âge avec find DEST -name 'backup-*.tar.gz' -mtime +7 -delete (vérifiez d'abord la commande find sans -delete).
4. Exécutez-le chaque nuit avec un timer systemd (voir le guide des tâches planifiées).
5. Testez une restauration une fois : décompressez une archive dans un dossier temporaire et comparez quelques fichiers.
Pièges : un slash final manquant dans rsync copie le dossier à l'intérieur de lui-même ; remplir le disque ; sauvegarder le dossier de sauvegarde dans lui-même.
