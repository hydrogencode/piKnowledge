source: bfdcaa43c244
title: Audio bei Stille trennen
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. Finde Stille mit ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null -.
2. Schneide an den gemeldeten Zeiten mit -ss und -to.
3. Überprüfe den Start und das Ende jedes Teils.
Pitfalls: Schwellenwert zu empfindlich.
