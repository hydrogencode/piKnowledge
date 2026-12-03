title: Generate tones, beeps or alarms
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Use tones only for alarms and tests, never as music for videos.
3. Play with aplay as the desktop user.
Pitfalls: using tones as background music.
