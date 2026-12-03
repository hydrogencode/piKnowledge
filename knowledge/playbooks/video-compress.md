title: Make a video smaller (WhatsApp, email)
keywords: video küçült, compress video, boyut düşür, whatsapp video, sıkıştır
1. Re-encode with H.264 and a higher CRF: ffmpeg -i in.mp4 -c:v libx264 -crf 28 -preset veryfast -c:a aac -b:a 96k out.mp4.
2. Lower the size too for big savings: -vf scale=-2:720.
3. For a size limit, calculate the bitrate from the target size and duration.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: crf too high making it blurry.
