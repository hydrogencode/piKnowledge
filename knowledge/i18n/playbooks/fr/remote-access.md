source: 37dfdb458d3f
title: Accès à distance au Pi (SSH, VNC, partage de fichiers)
keywords: ssh, uzaktan, remote, vnc, uzak masaüstü, remote desktop, dosya paylaş, file share, samba, scp, sftp, connect from phone, uzak bağlantı
1. SSH : sudo systemctl enable --now ssh ; connectez-vous avec ssh USER@PI-ADDRESS depuis le même réseau. Vérifiez l'adresse avec hostname -I.
2. Bureau à distance : Raspberry Pi OS inclut un serveur VNC (raspi-config nonint do_vnc 0, ou wayvnc sur Wayland) ; utilisez une application de visionneuse VNC sur le téléphone ou le PC.
3. Copier des fichiers : scp FILE USER@PI-ADDRESS:~/ ou une application SFTP ; pour le partage Windows, installez samba et partagez un seul dossier, pas tout le répertoire personnel.
4. Gardez les mots de passe forts et n'ouvrez pas ces ports sur le routeur ; pour un accès depuis l'extérieur de la maison, utilisez plutôt un VPN ou un tunnel.
5. Ne modifiez jamais les paramètres réseau d'une manière qui pourrait couper la connexion actuelle sans moyen de revenir en arrière.
Pièges : SSH désactivé sur les nouvelles images ; l'adresse du Pi qui change (réservez-la dans le routeur) ; des règles de pare-feu bloquant le port.
