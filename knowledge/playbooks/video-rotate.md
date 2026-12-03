title: Rotate or flip a video
keywords: video döndür, rotate video, ters video, yan video
1. Rotate 90 degrees: -vf transpose=1 (clockwise) or transpose=2 (counter-clockwise).
2. Flip: -vf hflip or vflip.
3. Phone videos may only have a rotation tag; check with ffprobe before re-encoding.
Pitfalls: double rotation from the metadata tag.
