title: Control volume from the terminal
keywords: ses ayarla terminal, wpctl, amixer
1. wpctl set-volume @DEFAULT_AUDIO_SINK@ 50% on PipeWire; amixer for ALSA.
Pitfalls: mixing PulseAudio and PipeWire tools.
