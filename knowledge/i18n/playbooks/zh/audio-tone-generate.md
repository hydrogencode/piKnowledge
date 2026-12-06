source: 636b0a108f6c
title: 生成音调、蜂鸣声或警报
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. 仅将音调用于警报和测试，切勿将其用作视频背景音乐。
3. 以桌面用户身份使用 aplay 进行播放。
Pitfalls: 将音调作为背景音乐使用。
