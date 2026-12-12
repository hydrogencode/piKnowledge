source: b1bdd706069a
title: Große Dateien aufteilen und zusammenfügen
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ dann mit cat part_* > file zusammenfügen.
2. Prüfen Sie die Prüfsumme der zusammengefügten Datei.
Fallen: falsche Reihenfolge beim Zusammenfügen.
