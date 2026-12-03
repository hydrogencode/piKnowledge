title: Make a timelapse video
keywords: timelapse, zaman atlamalı, hızlandırılmış video, time lapse, gün batımı
1. Take a photo every N seconds with rpicam-still in a loop or rpicam-still --timelapse.
2. Use fixed exposure and white balance to avoid flicker.
3. Join with ffmpeg -framerate 24 -pattern_type glob -i 'img*.jpg' -c:v libx264 -pix_fmt yuv420p out.mp4.
4. Check free disk space for the number of photos.
Pitfalls: flicker from auto exposure; running out of space overnight.
