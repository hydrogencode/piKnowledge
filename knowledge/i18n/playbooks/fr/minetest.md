source: 2174d1798241
titre: Minetest (Luanti) sur un Raspberry Pi
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Installation : sudo apt-get install -y minetest (le binaire est /usr/games/minetest ; le PATH de root peut ne pas inclure /usr/games).
2. Lancez en tant qu'utilisateur du bureau pour que la fenêtre apparaisse : minetest &, ou directement dans un monde : minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. S'il indique qu'il ne peut pas écrire debug.txt (Permission denied), ~/.minetest appartient à root suite à une exécution précédente en root : redonnez-le à l'utilisateur avec chown.
4. Une erreur de segmentation au démarrage signifie généralement qu'il a été lancé en tant que root sans affichage, ou que le pilote GPU a échoué ; lancez-le en tant qu'utilisateur avec DISPLAY=:0.
5. Contrôles : w a s d pour se déplacer (maintenir la touche), espace pour sauter, souris pour regarder, clic gauche pour creuser, clic droit pour placer, i pour l'inventaire, Échap pour le menu et libérer la souris, F5 pour la vue caméra.
6. Paramètres pour la vitesse sur un Pi : dans le menu, réduisez la portée de vue, désactivez l'éclairage doux et les shaders.
7. Pour quitter, utilisez Échap puis Exit to OS afin que le monde soit sauvegardé.
