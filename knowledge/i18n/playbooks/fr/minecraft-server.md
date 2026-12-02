source: 1f434370b523
title: Exécuter un serveur Minecraft Java sur un Raspberry Pi
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Installez Java 21 : sudo apt-get install -y openjdk-21-jre-headless; vérifiez avec java -version.
2. Créez un dossier (par exemple ~/mcserver) et récupérez le fichier jar du serveur depuis les téléchargements officiels de Paper (ou le fichier jar officiel du serveur vanilla). Vérifiez le fichier avec file NAME; ce doit être une archive Java, pas du HTML.
3. Premier démarrage : java -Xms1G -Xmx2G -jar server.jar --nogui. Il s'arrête et écrit eula.txt. L'utilisateur doit accepter le EULA; réglez eula=true seulement après avoir accepté.
4. Paramètres dans server.properties : view-distance 6 à 8 et simulation-distance 4 à 6 sur un Pi; online-mode=true maintient les comptes vérifiés.
5. Exécutez-le en tant que service systemd avec Restart=on-failure et WorkingDirectory défini, pour qu'il démarre après le boot; lisez les erreurs avec journalctl -u NAME.
6. Plugins (Paper) : placez les fichiers .jar dans plugins/ et redémarrez; vérifiez le journal pour les erreurs.
7. Les joueurs sur le même réseau se connectent avec l'adresse locale du Pi et le port 25565; y accéder depuis Internet nécessite une redirection de port ou un tunnel.
Pièges : manque de mémoire (-Xmx trop élevé pour la RAM du Pi); corruption du monde en tuant le serveur (utilisez la commande stop); alimentation faible sous charge.
