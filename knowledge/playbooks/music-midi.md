title: Play or render MIDI music
keywords: midi, müzik çal, fluidsynth, nota, melodi, synth
1. Install fluidsynth and a soundfont (fluid-soundfont-gm).
2. Render MIDI to WAV: fluidsynth -ni soundfont.sf2 song.mid -F out.wav -r 44100.
3. Convert to MP3 with ffmpeg.
Pitfalls: no soundfont gives silence.
