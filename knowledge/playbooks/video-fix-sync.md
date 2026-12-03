title: Fix audio that is out of sync
keywords: ses kayması, audio sync, dudak senkron, ses gecikmesi, out of sync
1. Shift audio with -itsoffset on the audio input and map video and audio from separate inputs.
2. Measure the offset on a clear event (a clap).
3. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: drift that grows over time needs a tempo change, not an offset.
