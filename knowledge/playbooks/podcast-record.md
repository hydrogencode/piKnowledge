title: Record a podcast or voice-over
keywords: podcast, seslendirme, voice over, mikrofon kayıt, ses kaydı yap
1. Find the microphone with arecord -l; record with arecord -f cd -d SECONDS out.wav, or ffmpeg with the pulse input.
2. Set input level so peaks stay below 0 dB.
3. Clean noise, normalize with loudnorm, export MP3 or Opus.
4. Check by listening and with volumedetect.
Pitfalls: clipping from too much gain.
