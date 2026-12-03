title: Extract frames from a video
keywords: kare çıkar, frame extract, videodan resim
1. -vf fps=1 out_%04d.png saves one frame per second; -ss TIME -frames:v 1 saves a single frame.
2. Use JPEG with -q:v 2 to save space.
Pitfalls: filling the disk with PNG frames.
