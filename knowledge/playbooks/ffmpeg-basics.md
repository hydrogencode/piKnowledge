title: Core ffmpeg patterns
keywords: ffmpeg, video işle, ffmpeg komut, encode
1. Input with -i, output name last; -c copy avoids re-encoding when only cutting or remuxing.
2. For H.264 use -c:v libx264 -crf 23 -preset veryfast; for audio -c:a aac -b:a 128k.
3. Check the result with ffprobe (duration, streams, resolution).
Pitfalls: re-encoding when -c copy would do.
