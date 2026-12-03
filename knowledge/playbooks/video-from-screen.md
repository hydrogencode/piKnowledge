title: Record a screen tutorial
keywords: ekran kaydı, screen recording, eğitim videosu, tutorial video, ekranı kaydet
1. Start ffmpeg -f x11grab as the desktop user in the background before the actions.
2. Record at 10 to 15 fps; add -f pulse -i default for sound if a microphone is used.
3. Do the steps slowly so viewers can follow.
4. Trim the start and end, then compress.
5. Check the result with ffprobe (duration, size) and look at a frame before saying it is done.
Pitfalls: recording as root; Wayland sessions need a different tool (wf-recorder).
