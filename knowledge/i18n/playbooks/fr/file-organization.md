source: de67aa374cad
title: Organiser, trouver et nettoyer des fichiers
keywords: dosya düzenle, organize, klasörle, sırala, sort files, temizle, clean, sil, delete, bul, find files, büyük dosyalar, large files, duplicate, kopya, rename, yeniden adlandır, dosyaları, dosyalarımı, klasörleri
1. Regardez avant de modifier : listez ce qui est présent (ls -la, find DIR -maxdepth 2, du -sh *) et montrez le plan pour les changements importants.
2. Déplacez dans des dossiers par type ou par date avec un script court ; affichez d'abord ce qu'il va faire (simulation), puis exécutez-le.
3. Ne supprimez jamais les fichiers de l'utilisateur sans demande préalable ; déplacez les fichiers douteux dans un dossier nommé to-delete à la place.
4. Trouvez les doublons par somme de contrôle (sha256sum) plutôt que par nom.
5. Renommez en masse avec précaution : conservez les extensions, évitez d'écraser (mv -n).
6. Résumez ce qui a changé (comptes et dossiers) à la fin.
Pièges : espaces dans les noms de fichiers ; fichiers cachés ; écrasement de fichiers portant le même nom.
