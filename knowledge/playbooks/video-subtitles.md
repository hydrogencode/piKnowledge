title: Add subtitles to a video
keywords: altyazı, subtitle, srt, altyazı ekle, burn subtitles, caption
1. Soft subtitles (can be turned off): ffmpeg -i in.mp4 -i subs.srt -c copy -c:s mov_text out.mp4.
2. Burned-in subtitles: -vf subtitles=subs.srt (re-encodes the video).
3. SRT files must be UTF-8 for Turkish letters.
4. Make subtitles from speech with whisper.cpp if the user wants automatic captions.
5. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: wrong encoding showing broken characters.
