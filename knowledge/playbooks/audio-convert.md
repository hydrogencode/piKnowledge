title: Convert audio files
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC is lossless; Opus is small and good for voice.
2. Batch convert with a loop over files.
3. Check with ffprobe.
Pitfalls: converting lossy to lossy repeatedly.
