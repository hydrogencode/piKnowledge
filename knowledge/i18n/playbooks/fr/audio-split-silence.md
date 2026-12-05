source: bfdcaa43c244
title: Découper l'audio au niveau des silences
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. Trouvez les silences avec ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null -.
2. Coupez aux moments indiqués avec -ss et -to.
3. Vérifiez le début et la fin de chaque partie.
Pièges : seuil trop sensible.
