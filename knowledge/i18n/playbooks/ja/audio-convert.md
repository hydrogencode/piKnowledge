source: ac33bdb5efbd
title: オーディオファイルの変換
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLACはロスレスです; Opusはサイズが小さく音声に適しています。
2. ファイルのループ処理を使用して一括変換します。
3. ffprobeで確認します。
Pitfalls: 非可逆圧縮から非可逆圧縮への繰り返し変換。
