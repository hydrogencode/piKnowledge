source: 841eba0aaa27
title: Écrire des scripts bash fiables
keywords: bash script, shell script, otomasyon scripti, betik, bash yaz
1. Commencez par un shebang bash et définissez set -euo pipefail.
2. Mettez les variables entre guillemets, utilisez des fonctions et vérifiez les commandes requises avec command -v.
3. Utilisez mktemp pour les fichiers temporaires et trap pour les nettoyer.
4. Exécutez shellcheck sur le script (apt shellcheck).
5. Enregistrez ce que fait le script afin que les problèmes puissent être trouvés.
Pièges : variables non entre guillemets ; analyse de la sortie de ls.
