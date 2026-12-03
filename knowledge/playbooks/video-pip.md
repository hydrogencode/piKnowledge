title: Picture in picture and side by side
keywords: picture in picture, pip, yan yana video, split screen, iki video
1. Small video in a corner: scale the second input and overlay it.
2. Side by side: hstack (same heights) or vstack (same widths).
3. Use the audio of one input with -map.
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: different heights for hstack.
