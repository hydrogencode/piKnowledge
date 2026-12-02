source: 05e32aeb9b53
title: 声音输出、音量和蓝牙音频
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. 使用 wpctl status (PipeWire, 新版 Pi OS) 或 aplay -l 列出输出设备；使用 wpctl set-default ID 设置默认接收器。
2. 音量：使用 wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) 或 amixer set Master 70%。
3. 测试声音：使用 speaker-test -t wav -c 2 -l 1，或使用 ffplay -nodisp -autoexit file.mp3 播放文件。
4. 蓝牙音箱：运行 bluetoothctl，然后依次执行 scan on、pair ADDRESS、connect ADDRESS、trust ADDRESS；请先将音箱置于配对模式。
5. 从麦克风录音：使用 arecord -d 5 -f cd test.wav，然后回放以进行检查。
6. 以桌面用户身份运行音频命令；声音服务器属于用户会话，而非 root 用户。
Pitfalls: 声音输出到 HDMI 而非耳机插孔；root 用户无法访问用户的 PipeWire；蓝牙设备未被信任，导致无法自动重连。
