title: Play all media formats
keywords: codec, oynatılmıyor, video açılmıyor, format desteklenmiyor, h265
1. ffmpeg and VLC from Raspberry Pi OS cover most formats.
2. H.265 4K is heavy on a Pi 4; the Pi 5 decodes HEVC in hardware.
3. Convert to H.264 for smooth playback on older Pis.
Pitfalls: 4K HEVC stutter on Pi 4.
