title: Cut a video at exact times
keywords: videoyu kes, belirli saniyeden kes
1. ffmpeg -ss START -to END -i in.mp4 -c:v libx264 -c:a aac out.mp4 for frame-accurate cuts.
Pitfalls: -c copy cutting at keyframes only.
