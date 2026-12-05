source: bfdcaa43c244
título: Dividir audio en silencios
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. Encuentra silencios con ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null -.
2. Corta en los tiempos reportados con -ss y -to.
3. Verifica el inicio y el final de cada parte.
Dificultades: umbral demasiado sensible.
