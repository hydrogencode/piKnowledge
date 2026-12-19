source: d78f3cacd394
title: マイクからの録音
keywords: mikrofon kaydı, ses kaydet, arecord
1. arecord -l lists devices; arecord -D plughw:1,0 -f cd -d 10 out.wav records 10 seconds.
2. 最初に短いテストで音量レベルを確認してください。
Pitfalls: カード番号の指定ミス。
