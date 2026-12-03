title: Speed up, slow down or reverse
keywords: hızlandır video, slow motion, ağır çekim, ters oynat, reverse, timelapse video
1. Faster: setpts=0.5*PTS for video and atempo=2.0 for audio.
2. Slower: setpts=2.0*PTS and atempo=0.5.
3. Reverse short clips with the reverse and areverse filters (needs memory).
4. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: reversing long videos runs out of memory.
