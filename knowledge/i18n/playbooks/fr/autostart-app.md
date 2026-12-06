source: 0171a2a4d4be
title: Démarrer un programme automatiquement après la connexion
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. Programmes GUI : un fichier .desktop dans le dossier autostart de l'utilisateur dans .config.
2. Programmes en arrière-plan : utilisez plutôt un service systemd.
3. Testez en vous déconnectant et en vous reconnectant ou en redémarrant (demandez d'abord à l'utilisateur).
Pièges : placer des applications GUI dans des services root.
