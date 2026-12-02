source: aac3b8324a6c
title: Créer et exécuter une petite application web (Flask)
keywords: flask, web app, website backend, site yap, web sitesi, uygulama, api, server, form, login page, todo app, panel
1. Installer : sudo apt-get install -y python3-flask (ou un venv avec pip install flask).
2. Placer l'application dans son propre dossier : app.py, templates/ pour HTML, static/ pour CSS et JS.
3. Exécuter sur toutes les interfaces lorsque d'autres appareils doivent y accéder : app.run(host défini sur toutes les interfaces, port 5000). Désactiver le mode debug pour tout service à longue durée d'exécution.
4. Tester sans navigateur : python3 -c avec app.test_client().get('/') et vérifier status_code 200 ainsi que le texte.
5. Ensuite, l'ouvrir dans Chromium en tant qu'utilisateur du bureau et prendre une capture d'écran pour vérifier que la page s'affiche correctement.
6. La maintenir en activité après la tâche : un service systemd avec WorkingDirectory et Restart=on-failure.
7. Stocker les données dans SQLite (module sqlite3) au lieu d'un fichier texte en présence de nombreux enregistrements.
Pièges : port déjà utilisé (le trouver avec ss -ltnp) ; modèle introuvable (mauvais nom de dossier) ; oubli de redémarrer après des modifications de code.
