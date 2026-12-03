title: Get the sound out of a video
keywords: sesi ayır, extract audio, mp3 yap, videodan ses, müziği çıkar
1. Copy the original audio: ffmpeg -i in.mp4 -vn -c:a copy out.m4a (if it is AAC).
2. Convert to MP3: ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 out.mp3.
3. Check with ffprobe.
Pitfalls: copying audio into a container that does not support its codec.
