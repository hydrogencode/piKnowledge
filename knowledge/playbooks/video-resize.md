title: Change video resolution
keywords: video boyut, çözünürlük düşür, resize video, 720p
1. -vf scale=-2:720 keeps the aspect ratio with an even width.
2. Lower resolution plus CRF 26 to 28 shrinks files a lot.
Pitfalls: upscaling does not add detail.
