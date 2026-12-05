source: 636b0a108f6c
title: Tonlar, bip sesleri veya alarmlar oluşturun
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Tonları yalnızca alarmlar ve testler için kullanın, videolar için asla müzik olarak kullanmayın.
3. Masaüstü kullanıcısı olarak aplay ile oynatın.
Pitfalls: tonları arka plan müziği olarak kullanmak.
