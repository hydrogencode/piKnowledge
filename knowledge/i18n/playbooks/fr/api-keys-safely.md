source: b2dfdb024db4
titre : Gérer les clés API et les mots de passe dans le code
keywords: api key, gizli anahtar, secret, şifre saklama, token saklama, env dosyası
1. Gardez les secrets dans des variables d'environnement ou un fichier avec le mode 600, en dehors du dossier de code.
2. Chargez-les au démarrage et ne les affichez jamais ; masquez-les dans les journaux.
3. Ajoutez le fichier de secrets à .gitignore.
4. Si une clé fuit, l'utilisateur doit la révoquer et en créer une nouvelle.
Pièges : clés dans les captures d'écran, les journaux ou l'historique git.
