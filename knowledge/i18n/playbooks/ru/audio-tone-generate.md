source: 636b0a108f6c
title: Генерация тонов, звуковых сигналов или тревог
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Используйте тоны только для тревог и тестов, никогда не используйте их в качестве музыки для видео.
3. Воспроизводите с помощью aplay от имени пользователя рабочего стола.
Pitfalls: использование тонов в качестве фоновой музыки.
