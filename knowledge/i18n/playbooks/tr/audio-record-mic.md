source: d78f3cacd394
title: Mikrofondan kayıt yapma
keywords: mikrofon kaydı, ses kaydet, arecord
1. arecord -l cihazları listeler; arecord -D plughw:1,0 -f cd -d 10 out.wav 10 saniyelik kayıt yapar.
2. Önce kısa bir test ile seviyeyi kontrol edin.
Pitfalls: yanlış kart numarası.
