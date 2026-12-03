title: Turn a wide video into a vertical short
keywords: dikey video, vertical, shorts, reels, tiktok formatı, 9:16
1. Crop the center: crop=ih*9/16:ih,scale=1080:1920 (or 720:1280 for speed).
2. Or blurred background: scale a blurred copy to fill and overlay the original in the middle.
3. Keep important content in the middle.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: cropping away the subject.
