source: b1bdd706069a
title: Разделение и объединение больших файлов
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ затем объедините с помощью cat part_* > file.
2. Проверьте контрольную сумму объединенного файла.
Pitfalls: неправильный порядок при объединении.
