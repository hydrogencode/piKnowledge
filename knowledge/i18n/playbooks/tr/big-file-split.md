source: b1bdd706069a
title: Büyük dosyaları böl ve birleştir
keywords: dosya böl, split, büyük dosya parçala, birleştir
1. split -b 19M file part_ komutunu kullanın, ardından cat part_* > file komutuyla birleştirin.
2. Birleştirilen dosyanın sağlama toplamını (checksum) kontrol edin.
Tuzaklar: birleştirme sırasında yanlış sıra.
