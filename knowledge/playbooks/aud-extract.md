title: Extract audio from a video
keywords: videodan sesi çıkar, mp3'e çevir
1. ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 out.mp3.
Pitfalls: re-encoding when copy would work.
