source: ac33bdb5efbd
title: Ses dosyalarını dönüştür
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC kayıpsızdır; Opus küçüktür ve ses için iyidir.
2. Dosyalar üzerinde bir döngü ile toplu dönüştürme yapın.
3. ffprobe ile kontrol edin.
Tuzaklar: kayıplı formatı sürekli kayıplı formata dönüştürmek.
