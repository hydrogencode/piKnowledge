title: Turn speech into text (Whisper)
keywords: konuşmayı yazıya çevir, speech to text, transkript, whisper, altyazı çıkar, ses yazıya
1. whisper.cpp runs offline on a Pi; build it and download a small model (tiny or base for speed).
2. Convert input to 16 kHz mono WAV first.
3. It can output SRT subtitles directly.
4. Larger models are more accurate but much slower on a Pi.
Pitfalls: using a huge model on a Pi.
