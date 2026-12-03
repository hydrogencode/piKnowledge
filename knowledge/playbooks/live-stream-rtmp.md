title: Live stream to YouTube or Twitch
keywords: canlı yayın, live stream, youtube canlı, twitch, rtmp, yayın aç
1. The user provides the stream key (keep it private).
2. Send with ffmpeg: input (screen or camera) to libx264 veryfast with a fixed bitrate and AAC audio, -f flv to the RTMP address with the key.
3. Keep 720p 30 fps on a Pi 4; check CPU and temperature.
4. Test with a private or unlisted stream first.
Pitfalls: key in logs; CPU overload dropping frames.
