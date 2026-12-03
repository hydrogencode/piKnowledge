title: Crop part of a video
keywords: video kırp, crop video, kenarları kes
1. Use -vf crop=W:H:X:Y; check the frame size first with ffprobe.
2. Keep width and height even numbers for H.264.
Pitfalls: odd dimensions failing to encode.
