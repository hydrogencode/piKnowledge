source: bfdcaa43c244
title: Разделение аудио по тишине
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. Найдите тишину с помощью ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null -.
2. Обрежьте аудио в указанное время с помощью -ss и -to.
3. Проверьте начало и конец каждой части.
Pitfalls: порог слишком чувствителен.
