title: Join several videos
keywords: video birleştir, merge videos, concat, videoları birleştir, art arda ekle
1. Same format clips: list them in a text file (file 'a.mp4' lines) and use ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4.
2. Different sizes or codecs: re-encode with the concat filter and scale each input to the same size first.
3. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: joining clips with different frame rates without re-encoding.
