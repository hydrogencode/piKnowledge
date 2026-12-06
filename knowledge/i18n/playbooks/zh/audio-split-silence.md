source: bfdcaa43c244
title: 使用静音分割音频
keywords: sessizlikte böl, split audio, parçalara ayır, chapter, kayıt böl
1. 使用 ffmpeg -af silencedetect=noise=-35dB:d=0.7 -f null - 查找静音片段。
2. 使用 -ss 和 -to 在报告的时间点进行切割。
3. 检查每个部分的开始和结束。
Pitfalls: 阈值过于敏感。
