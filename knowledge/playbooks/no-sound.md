title: No sound from the Pi
keywords: ses gelmiyor, no sound, ses yok, hoparlör çalışmıyor, audio not working, sessiz
1. Check the output device: wpctl status (PipeWire) or aplay -l; HDMI and the headphone jack are separate.
2. Set the right default sink and volume as the desktop user (wpctl set-default, wpctl set-volume).
3. Test with speaker-test -t wav -c 2 -l 1.
4. Programs run as root cannot reach the user's sound server; run players as the desktop user.
Pitfalls: muted output; wrong HDMI port on Pi 4.
