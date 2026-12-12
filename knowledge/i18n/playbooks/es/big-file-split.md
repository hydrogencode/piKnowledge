source: b1bdd706069a
título: Dividir y unir archivos grandes
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ luego une con cat part_* > file.
2. Verifica la suma de comprobación del archivo unido.
Dificultades: orden incorrecto al unir.
