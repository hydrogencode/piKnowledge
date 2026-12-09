title: Record with the Pi camera
keywords: pi kamera video, rpicam-vid
1. rpicam-vid -t 30000 -o clip.h264, then wrap into MP4 with ffmpeg -c copy.
Pitfalls: raw h264 without container.
