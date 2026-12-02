title: Sound output, volume and Bluetooth audio
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. List outputs with wpctl status (PipeWire, new Pi OS) or aplay -l; set the default sink with wpctl set-default ID.
2. Volume: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) or amixer set Master 70%.
3. Test sound: speaker-test -t wav -c 2 -l 1, or play a file with ffplay -nodisp -autoexit file.mp3.
4. Bluetooth speaker: bluetoothctl, then scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS; put the speaker in pairing mode first.
5. Record from a microphone: arecord -d 5 -f cd test.wav, then play it back to check.
6. Run audio commands as the desktop user; the sound server belongs to the user session, not root.
Pitfalls: sound going to HDMI instead of the jack; root cannot reach the user's PipeWire; Bluetooth device not trusted, so it does not reconnect.
