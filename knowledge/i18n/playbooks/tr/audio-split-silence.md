source: bfdcaa43c244
title: Sesi sessizliklerde böl
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null - ile sessizlikleri bulun.
2. Bildirilen zamanlarda -ss ve -to kullanarak kesin.
3. Her parçanın başlangıcını ve bitişini kontrol edin.
Pitfalls: eşik değeri çok hassas.
