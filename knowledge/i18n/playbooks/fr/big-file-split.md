source: b1bdd706069a
title: Diviser et joindre de gros fichiers
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ puis joindre avec cat part_* > file.
2. Vérifiez la somme de contrôle du fichier joint.
Pièges : mauvais ordre lors de la jointure.
