title: Convert video formats
keywords: video çevir, convert video, mkv to mp4, avi, mov, format değiştir
1. Try remuxing first (no quality loss): ffmpeg -i in.mkv -c copy out.mp4.
2. If the codec does not fit the container, re-encode: -c:v libx264 -pix_fmt yuv420p -c:a aac.
3. Check codecs with ffprobe.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: remuxing codecs MP4 does not support.
