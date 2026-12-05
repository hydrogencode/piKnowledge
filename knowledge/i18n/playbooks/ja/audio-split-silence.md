source: bfdcaa43c244
title: 音声を無音部分で分割する
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null - を使用して無音部分を検出します。
2. 報告された時間を使用して -ss および -to でカットします。
3. 各パートの開始時間と終了時間を確認します。
Pitfalls: しきい値が敏感すぎることがあります。
