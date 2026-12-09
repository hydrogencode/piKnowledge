title: Get a thumbnail from a video
keywords: videodan kapak resmi, küçük resim çıkar
1. ffmpeg -ss 5 -i in.mp4 -frames:v 1 thumb.jpg or the thumbnail filter.
Pitfalls: black first frames.
