source: 95f0b5a4f1f8
title: Réparer les paquets corrompus
keywords: apt bozuk, broken packages, dpkg hatası, unmet dependencies, paket hatası
1. Exécutez sudo dpkg --configure -a, puis sudo apt-get -f install.
2. Lisez les noms exacts des paquets dans l'erreur ; les paquets retenus ou en conflit y apparaissent.
3. Libérez de l'espace disque si les écritures échouent.
4. Évitez de mélanger des paquets provenant d'autres distributions.
Pièges : ajouter des PPA Ubuntu à Raspberry Pi OS.
