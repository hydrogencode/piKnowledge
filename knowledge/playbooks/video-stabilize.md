title: Stabilize shaky video
keywords: titreme, stabilize, sabitle, shaky video, vidstab
1. Two passes with vidstab: vidstabdetect to analyze, then vidstabtransform to fix.
2. It is slow on a Pi; test on a short part first.
3. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: ffmpeg build without vidstab.
