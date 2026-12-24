source: fd4f72328847
title: Kayıtlardaki arka plan gürültüsünü azaltın
keywords: gürültü azalt, noise reduction, ses temizle, uğultu, hiss
1. ffmpeg's afftdn filter reduces steady noise: -af afftdn=nf=-25.
2. sox noisered with a noise profile from a silent part works well.
3. Apply a high-pass filter (highpass=f=80) to remove rumble.
4. Listen to a short part before processing everything.
Pitfalls: removing too much makes voices robotic.
