source: 636b0a108f6c
title: トーン、ビープ音、またはアラームを生成する
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. アラームとテストにのみトーンを使用し、ビデオの音楽としては絶対に使用しないでください。
3. デスクトップユーザーとしてaplayで再生します。
Pitfalls: トーンをバックグラウンドミュージックとして使用すること。
