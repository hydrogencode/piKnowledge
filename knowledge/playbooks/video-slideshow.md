title: Video slideshow from photos
keywords: slayt gösterisi, slideshow, fotoğraflardan video, photo video, anı videosu
1. Give each photo the same size (scale and pad to 1920x1080 or 1080x1920).
2. Use ffmpeg with -framerate 1/3 and a glob of images for 3 seconds per photo, or the concat demuxer with durations.
3. Add music with -stream_loop -1 and -shortest; fade out at the end.
4. Crossfades need the xfade filter.
5. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: photos of different sizes breaking the encode.
