title: Add a logo or text to a video
keywords: filigran, watermark, logo ekle, yazı ekle video, overlay
1. Logo: ffmpeg -i in.mp4 -i logo.png -filter_complex overlay=W-w-20:H-h-20 out.mp4.
2. Text: drawtext with fontfile, text, fontsize, fontcolor and a semi-transparent box.
3. Keep it small and out of the way.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: missing font file for drawtext.
