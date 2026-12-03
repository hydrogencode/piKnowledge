title: Cut a part out of a video
keywords: video kes, trim video, kırp, video kısalt, cut video, parça al
1. Fast cut without re-encoding: ffmpeg -ss START -i in.mp4 -t LENGTH -c copy out.mp4 (cuts at keyframes).
2. Exact cut: re-encode with -c:v libx264 -c:a aac.
3. Times can be seconds or HH:MM:SS.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: copy mode starting a few seconds early or late.
